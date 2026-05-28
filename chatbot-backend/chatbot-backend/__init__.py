import azure.functions as func
import json
import logging

RESPONSES = {
    "greeting": ["hello", "hi", "hey", "good morning", "good evening", "howdy"],
    "hours": ["hours", "timing", "open", "available", "availability", "business hours", "working hours", "when"],
    "contact": ["contact", "email", "phone", "reach", "call", "support", "help"],
    "pricing": ["price", "cost", "pricing", "plans", "fees", "charge", "subscription", "how much"],
    "refund": ["refund", "return", "cancel", "money back", "policy"],
    "delivery": ["shipping", "delivery", "track", "dispatch", "order", "when will"],
    "account": ["password", "login", "account", "forgot", "reset", "sign in", "access"],
    "bye": ["bye", "goodbye", "thanks", "thank you", "see you", "cya"]
}

ANSWERS = {
    "greeting": "Hello! Good to see you. I'm Nova, your AI assistant. How can I help you today? You can ask me about pricing, delivery, refunds, working hours, or contact information.",
    "hours": "Our business hours are Monday to Friday, 9 AM to 6 PM IST. We are closed on weekends and public holidays. For urgent matters outside these hours, please email us.",
    "contact": "You can reach our support team at support@company.com or call us at +91-9999999999. We typically respond within 24 hours on business days.",
    "pricing": "We offer three plans: Starter (free), Pro ($29/month), and Enterprise (custom pricing). Each plan includes different features. Would you like more details about a specific plan?",
    "refund": "We have a 30-day money-back guarantee. To request a refund, contact our support team with your order ID. Refunds are processed within 5 to 7 business days to your original payment method.",
    "delivery": "Orders are typically processed within 1 to 2 business days and delivered within 3 to 5 business days. You will receive a tracking link via email once your order is dispatched.",
    "account": "To reset your password, click the Forgot Password link on the login page. A reset link will be sent to your registered email address. If you still have trouble, contact our support team.",
    "bye": "Thank you for reaching out to Nova Support! Have a wonderful day. Feel free to come back anytime if you have more questions."
}

DEFAULT_RESPONSES = [
    "That's a great question. Could you provide more details so I can assist you better?",
    "I want to make sure I help you correctly. Could you rephrase that?",
    "I am here to help with pricing, delivery, refunds, business hours, and contact details. What would you like to know?",
    "I didn't quite catch that. Try asking about our plans, delivery times, or how to contact us."
]

def main(req: func.HttpRequest) -> func.HttpResponse:
    logging.info('Nova chatbot triggered.')

    if req.method == 'OPTIONS':
        return func.HttpResponse(
            status_code=200,
            headers={
                'Access-Control-Allow-Origin': '*',
                'Access-Control-Allow-Methods': 'POST, OPTIONS',
                'Access-Control-Allow-Headers': 'Content-Type'
            }
        )

    try:
        body = req.get_json()
        user_message = body.get('message', '').lower().strip()
    except Exception:
        return func.HttpResponse(
            json.dumps({"answer": "Invalid request."}),
            status_code=400,
            mimetype="application/json",
            headers={'Access-Control-Allow-Origin': '*'}
        )

    answer = None
    for category, keywords in RESPONSES.items():
        if any(word in user_message for word in keywords):
            answer = ANSWERS[category]
            break

    if not answer:
        import hashlib
        index = int(hashlib.md5(user_message.encode()).hexdigest(), 16) % len(DEFAULT_RESPONSES)
        answer = DEFAULT_RESPONSES[index]

    return func.HttpResponse(
        json.dumps({"answer": answer}),
        mimetype="application/json",
        headers={'Access-Control-Allow-Origin': '*'}
    )