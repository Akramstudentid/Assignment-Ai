from django.db import models
import uuid

class Agent(models.Model):
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    name = models.CharField(max_length=200)
    persona = models.TextField()
    language_mode = models.CharField(max_length=20)
    safety_mode = models.CharField(max_length=20)
    confidence_threshold = models.FloatField(default=0.7)

class Log(models.Model):
    session_id = models.CharField(max_length=100)
    agent = models.ForeignKey(Agent, on_delete=models.CASCADE)
    message = models.TextField()
    intent = models.CharField(max_length=100)
    confidence = models.FloatField()
    action = models.CharField(max_length=50)
    tool_name = models.CharField(max_length=100, null=True, blank=True)
    tool_status = models.CharField(max_length=50, null=True, blank=True)
    safety_status = models.CharField(max_length=50)
    latency_ms = models.IntegerField()
    created_at = models.DateTimeField(auto_now_add=True)
