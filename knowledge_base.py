"""
Sample knowledge base for a fictional SaaS product ("Flowbase").
In production this would be pulled from a database, Notion, Confluence, etc.
and re-indexed automatically whenever content changes (see README for the
n8n-triggered re-index hook).
"""

KNOWLEDGE_BASE = [
    {
        "id": "kb-001",
        "category": "Billing",
        "question": "How do I upgrade my plan?",
        "answer": "Go to Settings > Billing > Change Plan, pick the new tier, and confirm. "
                  "The new plan is prorated and takes effect immediately.",
    },
    {
        "id": "kb-002",
        "category": "Billing",
        "question": "Can I get a refund?",
        "answer": "Refunds are available within 14 days of purchase for annual plans. "
                  "Monthly plans are non-refundable but can be cancelled anytime to stop future charges.",
    },
    {
        "id": "kb-003",
        "category": "Account",
        "question": "How do I reset my password?",
        "answer": "Click 'Forgot password' on the login screen. A reset link is emailed to you and "
                  "expires after 30 minutes.",
    },
    {
        "id": "kb-004",
        "category": "Account",
        "question": "How do I add a teammate to my workspace?",
        "answer": "Go to Settings > Team > Invite Member, enter their email, and choose a role "
                  "(Admin, Editor, or Viewer). They'll receive an invite email.",
    },
    {
        "id": "kb-005",
        "category": "API",
        "question": "Where do I find my API key?",
        "answer": "API keys live under Settings > Developer > API Keys. You can generate scoped keys "
                  "for production and sandbox environments separately.",
    },
    {
        "id": "kb-006",
        "category": "API",
        "question": "What are the API rate limits?",
        "answer": "Free plans are limited to 60 requests/minute. Pro and Enterprise plans get 600 "
                  "and 6000 requests/minute respectively. Rate limit headers are returned on every response.",
    },
    {
        "id": "kb-007",
        "category": "Integrations",
        "question": "Does Flowbase integrate with Slack?",
        "answer": "Yes. Go to Settings > Integrations > Slack and authorize the app. You can route "
                  "workflow alerts to any channel.",
    },
    {
        "id": "kb-008",
        "category": "Troubleshooting",
        "question": "Why is my sync stuck at 'Pending'?",
        "answer": "This usually means the connected data source revoked access. Reconnect it under "
                  "Settings > Data Sources, then click Retry Sync.",
    },
    {
        "id": "kb-009",
        "category": "Troubleshooting",
        "question": "I'm getting a 401 error from the API",
        "answer": "A 401 means the API key is invalid, expired, or missing from the Authorization header. "
                  "Double check you're sending 'Authorization: Bearer <key>'.",
    },
    {
        "id": "kb-010",
        "category": "Account",
        "question": "How do I delete my account?",
        "answer": "Go to Settings > Account > Danger Zone > Delete Account. This is permanent and removes "
                  "all workspace data after a 7-day grace period.",
    },
]
