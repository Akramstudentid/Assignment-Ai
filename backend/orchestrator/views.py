from rest_framework.decorators import api_view
from rest_framework.response import Response
from .router import classify_intent
from .tools import order_lookup
from .models import Agent, Log
import time

@api_view(['POST'])
def run_agent(request):
     start = time.time()

     agent = Agent.objects.first()
     message = request.data.get("message", "")

     intent, confidence = classify_intent(message)

     action = "answer"
     tool_output = None

     if confidence < agent.confidence_threshold:
         action = "escalate"

     if intent == "order_status":
         action = "tool_call"
         tool_output = order_lookup("1234")

     latency = int((time.time() - start) * 1000)

     Log.objects.create(
         session_id="default",
         agent=agent,
         message=message,
         intent=intent,
         confidence=confidence,
         action=action,
         tool_name="order_lookup" if tool_output else None,
         tool_status=tool_output["status"] if tool_output else None,
         safety_status="safe",
         latency_ms=latency
     )

     return Response({
         "intent": intent,
         "confidence": confidence,
         "action": action,
         "tool_output": tool_output,
         "latency_ms": latency
     })
