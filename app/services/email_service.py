"""
Email Service for sending notifications
"""
import logging
import smtplib
from email.message import EmailMessage
from typing import Optional, Sequence

logger = logging.getLogger(__name__)


def send_email_notification(
    smtp_host: str,
    smtp_port: int,
    smtp_user: str,
    smtp_pass: str,
    mail_from: str,
    to_emails: Sequence[str],
    subject: str,
    body: str,
    html_body: Optional[str] = None
) -> bool:
    """
    Send an email via SMTP
    Returns True if sent, else False
    """
    try:
        if not (smtp_host and smtp_user and smtp_pass and mail_from):
            logger.warning("SMTP not configured (missing env vars), skipping email notification")
            return False

        # Normalize recipients and drop empties
        recipients = [addr for addr in (to_emails or []) if addr]
        if not recipients:
            logger.warning("No recipients provided for email notification")
            return False

        msg = EmailMessage()
        msg["From"] = mail_from
        msg["To"] = ", ".join(recipients)
        msg["Subject"] = subject
        msg.set_content(body or "")

        if html_body:
            msg.add_alternative(html_body, subtype="html")

        with smtplib.SMTP(smtp_host, smtp_port) as server:
            server.starttls()
            server.login(smtp_user, smtp_pass)
            server.send_message(msg)

        logger.info(f"Notification email sent to {recipients}")
        return True
    except Exception as e:
        logger.error(f"Failed to send email to {recipients}: {e}")
        return False


def generate_confirmation_email_html(data: dict) -> str:
    """Generate HTML email for order confirmation"""
    return f"""
<!DOCTYPE html>
<html lang="de">
<head>
    <meta charset="UTF-8">
    <style>
        body {{ font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif; line-height: 1.6; color: #333; }}
        .container {{ max-width: 600px; margin: 0 auto; padding: 20px; }}
        .header {{ background: linear-gradient(135deg, #003366 0%, #0078D4 100%); color: white; padding: 30px; border-radius: 8px 8px 0 0; text-align: center; }}
        .header h1 {{ margin: 0; font-size: 24px; }}
        .content {{ background: #f9f9f9; padding: 30px; border: 1px solid #e0e0e0; }}
        .section {{ margin-bottom: 20px; }}
        .section-title {{ font-weight: bold; color: #003366; border-bottom: 2px solid #0078D4; padding-bottom: 10px; margin-bottom: 15px; }}
        .field {{ margin: 10px 0; }}
        .label {{ font-weight: bold; color: #003366; }}
        .value {{ margin-left: 10px; }}
        .badge {{ display: inline-block; padding: 5px 10px; border-radius: 4px; font-size: 12px; font-weight: bold; background: #E7F3FF; color: #003366; }}
        .footer {{ background: #f0f0f0; padding: 20px; text-align: center; font-size: 12px; color: #666; border-radius: 0 0 8px 8px; }}
        .success-banner {{ background: #D4EDDA; border-left: 4px solid #28a745; padding: 15px; margin-bottom: 20px; border-radius: 4px; }}
        .success-banner p {{ margin: 0; color: #155724; font-weight: bold; }}
    </style>
</head>
<body>
    <div class="container">
        <div class="header">
            <h1>📋 Bestellbestätigung</h1>
            <p>Azure Subscription Order Confirmation</p>
        </div>
        
        <div class="content">
            <div class="success-banner">
                <p>✓ Ihre Bestellung wurde erfolgreich eingegeben</p>
                <p>Your order has been successfully submitted</p>
            </div>

            <div class="section">
                <div class="section-title">Subscription Details</div>
                <div class="field">
                    <span class="label">Subscription Name:</span>
                    <span class="value"><strong>{data.get('subscriptionName', 'N/A')}</strong></span>
                </div>
                <div class="field">
                    <span class="label">Project/Vorhaben:</span>
                    <span class="value">{data.get('projectName', 'N/A')}</span>
                </div>
                <div class="field">
                    <span class="label">Environments:</span>
                    <span class="value">
                        {' '.join([f'<span class="badge">{env.strip()}</span>' for env in data.get('environments', '').split(',')])}
                    </span>
                </div>
            </div>

            <div class="section">
                <div class="section-title">Requester Details</div>
                <div class="field">
                    <span class="label">Responsible Person:</span>
                    <span class="value">{data.get('responsible', 'N/A')}</span>
                </div>
                <div class="field">
                    <span class="label">Email:</span>
                    <span class="value">{data.get('responsibleEmail', 'N/A')}</span>
                </div>
            </div>

            <div class="section" style="background: #FFF3CD; border-left: 4px solid #FFC107; padding: 15px; border-radius: 4px; margin-top: 20px;">
                <p style="margin: 0; color: #856404;"><strong>⏳ Nächste Schritte / Next Steps:</strong></p>
                <p style="margin: 5px 0 0 0; color: #856404; font-size: 14px;">
                    Ihre Bestellung wird von unserem Cloud-Team überprüft und genehmigt. Sie erhalten eine weitere Benachrichtigung, sobald die Subscription erstellt wird.
                </p>
            </div>
        </div>

        <div class="footer">
            <p>Azure Subscription Ordering System - Contoso University</p>
            <p>Bitte nicht antworten auf diese Email / Please do not reply to this email</p>
        </div>
    </div>
</body>
</html>
    """


def generate_confirmation_email_text(data: dict) -> str:
    """Generate text version of confirmation email"""
    return f"""
BESTELLBESTÄTIGUNG / ORDER CONFIRMATION
======================================

Subscription Name: {data.get('subscriptionName', 'N/A')}
Project/Vorhaben: {data.get('projectName', 'N/A')}
Environments: {data.get('environments', 'N/A')}

REQUESTER DETAILS
-----------------
Responsible Person: {data.get('responsible', 'N/A')}
Email: {data.get('responsibleEmail', 'N/A')}

NEXT STEPS
----------
Ihre Bestellung wird von unserem Cloud-Team überprüft und genehmigt.
Your order will be reviewed and approved by our Cloud Team.

Azure Subscription Ordering System - Contoso University
Bitte nicht antworten auf diese Email / Please do not reply to this email
    """
