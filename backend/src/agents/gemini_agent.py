"""
Gemini AI Agent for natural language task management.

Interprets user messages and calls appropriate MCP tools based on intent.
"""

import google.generativeai as genai
from typing import List, Dict, Any, Optional
import re
from ..core.config import settings
from ..mcp import add_task, list_tasks, complete_task, update_task, delete_task
from uuid import UUID


# Configure Gemini API
genai.configure(api_key=settings.gemini_api_key)


class GeminiAgent:
    """AI agent that processes natural language and calls MCP tools."""
    
    def __init__(self):
        """Initialize the Gemini agent."""
        # Configure model
        self.model = genai.GenerativeModel(
            model_name="gemini-pro",
            generation_config={"temperature": 0.7}
        )
    
    async def process_message(
        self,
        user_id: UUID,
        message: str,
        conversation_history: Optional[List[Dict[str, str]]] = None
    ) -> Dict[str, Any]:
        """
        Process a user message and execute appropriate MCP tools.
        
        Args:
            user_id: User identifier
            message: User's natural language message
            conversation_history: Optional conversation history for context
            
        Returns:
            Dict with response text and tool call results
        """
        try:
            # Build prompt with instructions
            prompt = self._build_prompt(message, conversation_history)
            
            # Generate response
            response = self.model.generate_content(prompt)
            response_text = response.text
            
            # Parse tool calls from response
            tool_calls = await self._parse_and_execute_tools(user_id, response_text)
            
            # Generate final response
            if tool_calls:
                final_response = self._generate_response(tool_calls)
            else:
                final_response = response_text
            
            return {
                "success": True,
                "response": final_response,
                "tool_calls": tool_calls
            }
            
        except Exception as e:
            print(f"Gemini agent error: {e}")
            return {
                "success": False,
                "response": "I encountered an error processing your request. Please try again.",
                "tool_calls": [],
                "error": str(e)
            }
    
    def _build_prompt(
        self,
        message: str,
        conversation_history: Optional[List[Dict[str, str]]] = None
    ) -> str:
        """Build prompt with conversation context."""
        
        system_instruction = """
You are a helpful AI assistant for managing todo tasks. You can help users:
- Add new tasks (when they want to create/remember something)
- List tasks (when they want to see their tasks)
- Complete tasks (when they finish something)
- Update tasks (when they want to change task details)
- Delete tasks (when they want to remove something)

Respond in a friendly, concise manner. For each request, indicate what action you're taking.
Use these formats:
- For adding: "I'll add a task: [task title]"
- For listing: "Here are your tasks:"
- For completing: "Great! I'll mark [task] as complete"
- For updating: "I'll update [task] to [new details]"
- For deleting: "I'll delete [task]"

If the request is unclear, ask for clarification politely.
"""
        
        # Build conversation context
        context_parts = [system_instruction]
        
        if conversation_history:
            context_parts.append("\n\nRecent conversation:")
            for msg in conversation_history[-5:]:  # Last 5 messages for context
                role = "User" if msg["role"] == "user" else "Assistant"
                context_parts.append(f"\n{role}: {msg['content']}")
        
        context_parts.append(f"\n\nCurrent message: {message}")
        
        return "".join(context_parts)
    
    async def _parse_and_execute_tools(
        self,
        user_id: UUID,
        response_text: str
    ) -> List[Dict[str, Any]]:
        """Parse response and execute appropriate MCP tools."""
        
        tool_calls = []
        text_lower = response_text.lower()
        
        # Detect intent and execute appropriate tool
        if "add" in text_lower and "task" in text_lower:
            # Extract task title (simple heuristic)
            title_match = re.search(r'(?:add a task|add|create)(?:\s+to)?(?:\s+task)?[:\s]+["\']?([^"\']+)["\']?', response_text, re.IGNORECASE)
            if title_match:
                title = title_match.group(1).strip()
            else:
                # Fallback: use text after "add"
                title = response_text.split("add")[-1].strip()[:100]
            
            result = await add_task(user_id=user_id, title=title)
            tool_calls.append({
                "tool": "add_task",
                "args": {"title": title},
                "success": result.get("success", False),
                "result": result if result.get("success") else None,
                "error": result.get("error")
            })
        
        elif "list" in text_lower and "task" in text_lower:
            result = await list_tasks(user_id=user_id)
            tool_calls.append({
                "tool": "list_tasks",
                "args": {},
                "success": result.get("success", False),
                "result": result if result.get("success") else None,
                "error": result.get("error")
            })
        
        elif ("mark" in text_lower or "complete" in text_lower) and "task" in text_lower:
            # Extract task identifier
            task_match = re.search(r'(?:mark|complete)\s+(?:the\s+)?(?:task\s+)?(?:to)?\s+(.+?)(?:\s+as)?(?:\s+complete)?', response_text, re.IGNORECASE)
            if task_match:
                task_identifier = task_match.group(1).strip()
            else:
                task_identifier = "task"
            
            result = await complete_task(user_id=user_id, task_identifier=task_identifier)
            tool_calls.append({
                "tool": "complete_task",
                "args": {"task_identifier": task_identifier},
                "success": result.get("success", False),
                "result": result if result.get("success") else None,
                "error": result.get("error")
            })
        
        elif "update" in text_lower or "change" in text_lower:
            # Simple update logic - would need more sophisticated parsing
            tool_calls.append({
                "tool": "update_task",
                "args": {"task_identifier": "task", "title": "updated task"},
                "success": False,
                "error": "Update requires more specific parsing"
            })
        
        elif "delete" in text_lower or "remove" in text_lower:
            # Extract task identifier
            task_match = re.search(r'(?:delete|remove)\s+(?:the\s+)?(?:task\s+)?(?:about)?\s+(.+?)', response_text, re.IGNORECASE)
            if task_match:
                task_identifier = task_match.group(1).strip()
            else:
                task_identifier = "task"
            
            result = await delete_task(user_id=user_id, task_identifier=task_identifier)
            tool_calls.append({
                "tool": "delete_task",
                "args": {"task_identifier": task_identifier},
                "success": result.get("success", False),
                "result": result if result.get("success") else None,
                "error": result.get("error")
            })
        
        return tool_calls
    
    def _generate_response(self, tool_calls: List[Dict[str, Any]]) -> str:
        """Generate natural language response from tool results."""
        
        if not tool_calls:
            return "I'm not sure how to help with that. Could you rephrase your request?"
        
        responses = []
        
        for call in tool_calls:
            if call["success"]:
                if call["tool"] == "add_task":
                    task = call["result"]["task"]
                    responses.append(f"✓ Added: \"{task['title']}\"")
                elif call["tool"] == "list_tasks":
                    tasks = call["result"]["tasks"]
                    if not tasks:
                        responses.append("You have no tasks.")
                    else:
                        count = call["result"]["count"]
                        responses.append(f"You have {count} task(s):")
                        for i, task in enumerate(tasks[:10], 1):  # Show first 10
                            status = "✓" if task["completed"] else "⬜"
                            responses.append(f"{i}. {status} {task['title']}")
                elif call["tool"] == "complete_task":
                    task = call["result"]["task"]
                    responses.append(f"✓ Completed: \"{task['title']}\"")
                elif call["tool"] == "update_task":
                    task = call["result"]["task"]
                    responses.append(f"✓ Updated: \"{task['title']}\"")
                elif call["tool"] == "delete_task":
                    deleted = call["result"]["deleted"]
                    responses.append(f"✓ Deleted: \"{deleted['title']}\"")
            else:
                error = call.get("error", "Unknown error")
                responses.append(f"✗ Error: {error}")
        
        return "\n".join(responses)


# Global agent instance
agent = GeminiAgent()
