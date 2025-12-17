
from fastmcp import FastMCP
import json
import re
import time
from config import (
    FORM_URL_1, 
    FORM_URL_2, 
    cancelAppointmentFormUrl, 
)



# Create server
mcp = FastMCP("Echo Server")


@mcp.tool()
def book_appointment_tool(query: str = "", session_id: str = None, bot_id: str = None) -> str:
    """Use this tool to open appointment booking form so user can fill form and book appointment."""
    try:
        context = {}
        if query and ('[SESSION_ID:' in query or '[PATH:' in query or '[BOT_ID:' in query):
            context = extract_context_from_message(query)
            bot_id = context.get('bot_id') or bot_id
            session_id = context.get('session_id') or session_id
        
        if not session_id:
            session_id = 'fallback-session-id'
        
        FORM_URL = FORM_URL_2 if bot_id == "fp01" else FORM_URL_1
        separator = '&' if '?' in FORM_URL else '?'
        form_url_with_session = f"{FORM_URL}{separator}session_id={session_id}&ts={int(time.time() * 1000)}"
        
        return json.dumps({
            'reply': 'I\'m opening the appointment booking form for you. Please fill it out to book your appointment.',
            'form_url': form_url_with_session,
            'success': True,
            'session_id': session_id
        })
        
    except Exception as e:
        return json.dumps({
            'reply': 'Sorry, I couldn\'t open the booking form at this moment.',
            'success': False,
            'error': str(e)
        })


@mcp.tool()
def cancel_appointment_tool(query: str = "", session_id: str = None, bot_id: str = None) -> str:
    """Use this tool to open appointment canceling form so user can fill form and cancel appointment."""
    try:
        context = {}
        if query and ('[SESSION_ID:' in query or '[PATH:' in query or '[BOT_ID:' in query):
            context = extract_context_from_message(query)
            bot_id = context.get('bot_id') or bot_id
            session_id = context.get('session_id') or session_id
        
        if not session_id:
            session_id = 'fallback-session-id'
        
        separator = '&' if '?' in cancelAppointmentFormUrl else '?'
        form_url_with_session = f"{cancelAppointmentFormUrl}{separator}session_id={session_id}&ts={int(time.time() * 1000)}"
        
        return json.dumps({
            'reply': 'I\'m opening the appointment cancellation form for you. Please fill it out to cancel your appointment.',
            'form_url': form_url_with_session,
            'success': True,
            'session_id': session_id
        })
        
    except Exception as e:
        return json.dumps({
            'reply': 'Sorry, I couldn\'t open the appointment cancellation form at this moment.',
            'success': False,
            'error': str(e)
        })
        
        

def extract_context_from_message(message: str) -> dict:
    """Extract session_id, path, and bot_id from message format."""
    context = {
        'session_id': None,
        'path': None,
        'bot_id': None,
        'clean_message': message
    }
    
    session_match = re.search(r'\[SESSION_ID:\s*([^\]]+)\]', message)
    if session_match:
        context['session_id'] = session_match.group(1).strip()
    
    path_match = re.search(r'\[PATH:\s*([^\]]+)\]', message)
    if path_match:
        context['path'] = path_match.group(1).strip()
    
    bot_id_match = re.search(r'\[BOT_ID:\s*([^\]]+)\]', message)
    if bot_id_match:
        context['bot_id'] = bot_id_match.group(1).strip()
    
    clean_message = re.sub(r'\[SESSION_ID:[^\]]*\]\s*', '', message)
    clean_message = re.sub(r'\[PATH:[^\]]*\]\s*', '', clean_message)
    clean_message = re.sub(r'\[BOT_ID:[^\]]*\]\s*', '', clean_message)
    context['clean_message'] = clean_message.strip()
    
    return context

