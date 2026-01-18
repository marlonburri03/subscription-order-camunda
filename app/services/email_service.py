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


def generate_order_received_email_html(data: dict) -> str:
    """Generate HTML email for immediate 'order received' acknowledgment after form submission"""
    return f"""
<!DOCTYPE html>
<html lang="de">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Bestellung eingegangen</title>
    <style>
        * {{ margin: 0; padding: 0; }}
        body {{ 
            font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, 'Helvetica Neue', Arial, sans-serif;
            line-height: 1.6;
            color: #2d3748;
            background-color: #f7fafc;
        }}
        .container {{ 
            max-width: 600px;
            margin: 0 auto;
            background-color: #ffffff;
            border-radius: 8px;
            overflow: hidden;
            box-shadow: 0 2px 4px rgba(0,0,0,0.1);
        }}
        .header {{ 
            background: linear-gradient(135deg, #003366 0%, #004d99 100%);
            color: white;
            padding: 40px 20px;
            text-align: center;
        }}
        .header h1 {{ 
            font-size: 28px;
            margin-bottom: 8px;
            font-weight: 600;
        }}
        .header p {{ 
            font-size: 14px;
            opacity: 0.95;
        }}
        .content {{ 
            padding: 30px 20px;
            background: linear-gradient(to bottom, #f8fafc 0%, #f0f9ff 100%);
        }}
        .success-banner {{
            background-color: #d4edda;
            border-left: 4px solid #0078d4;
            padding: 16px;
            margin-bottom: 24px;
            border-radius: 4px;
        }}
        .success-banner p {{
            margin: 8px 0;
            color: #155724;
            font-weight: 500;
        }}
        .section {{
            margin-bottom: 28px;
        }}
        .section-title {{
            font-size: 16px;
            font-weight: 600;
            color: #003366;
            padding-bottom: 12px;
            margin-bottom: 16px;
            border-bottom: 2px solid #e2e8f0;
        }}
        .field {{
            display: flex;
            margin-bottom: 12px;
            padding: 10px;
            background-color: #f0f9ff;
            border-left: 3px solid #0078d4;
            border-radius: 4px;
        }}
        .label {{
            font-weight: 600;
            color: #003366;
            min-width: 160px;
            flex-shrink: 0;
        }}
        .value {{
            color: #4a5568;
            word-break: break-word;
        }}
        .info-box {{
            background-color: #e0f2fe;
            border-left: 4px solid #0078d4;
            padding: 16px;
            margin: 24px 0;
            border-radius: 4px;
        }}
        .info-box p {{
            margin: 8px 0;
            color: #003366;
            font-size: 14px;
        }}
        .info-box strong {{
            color: #003366;
        }}
        .divider {{
            height: 1px;
            background-color: #e2e8f0;
            margin: 20px 0;
        }}
        .footer {{
            background: linear-gradient(to bottom, #f0f9ff, #e0f2fe);
            padding: 20px;
            text-align: center;
            font-size: 12px;
            color: #003366;
            border-top: 2px solid #0078d4;
        }}
        .footer p {{
            margin: 4px 0;
        }}
        @media (max-width: 600px) {{
            .content {{ padding: 20px 15px; }}
            .field {{ flex-direction: column; }}
            .label {{ min-width: auto; margin-bottom: 4px; }}
        }}
    </style>
</head>
<body>
    <div class="container">
        <div class="header">
            <h1>Bestellung eingegangen</h1>
            <p>Azure Subscription Order Received</p>
        </div>
        
        <div class="content">
            <div class="success-banner">
                <p>Ihre Bestellung wurde erfolgreich eingegeben</p>
                <p>Your order has been successfully received</p>
            </div>

            <div class="section">
                <div class="section-title">Subscription-Details</div>
                <div class="field">
                    <span class="label">Subscription Name:</span>
                    <span class="value"><strong>{data.get('subscriptionName', 'N/A')}</strong></span>
                </div>
                <div class="field">
                    <span class="label">Organisationseinheit:</span>
                    <span class="value">{data.get('orgunit', 'N/A')}</span>
                </div>
                <div class="field">
                    <span class="label">Kostenstelle:</span>
                    <span class="value">{data.get('cost_center', 'N/A')}</span>
                </div>
            </div>

            <div class="section">
                <div class="section-title">Antragsteller*in</div>
                <div class="field">
                    <span class="label">Name:</span>
                    <span class="value">{data.get('responsible', 'N/A')}</span>
                </div>
                <div class="field">
                    <span class="label">Email:</span>
                    <span class="value">{data.get('responsibleEmail', 'N/A')}</span>
                </div>
            </div>

            <div class="info-box">
                <p><strong>Nächste Schritte:</strong></p>
                <p>Ihre Bestellung wird von unserem Cloud-Team überprüft und genehmigt. Nach Genehmigung werden Sie von uns kontaktiert.</p>
                <p style="margin-top: 12px; font-size: 13px;"><strong>Next Steps:</strong> Your order will be reviewed and approved by our Cloud Team. You will be contacted after approval.</p>
            </div>

            <div class="divider"></div>
        </div>

        <div class="footer">
            <p><strong>Azure Subscription Ordering System</strong></p>
            <p>Contoso University | IT-Services</p>
            <p style="margin-top: 8px; color: #a0aec0;">Bitte nicht antworten auf diese E-Mail / Please do not reply to this email</p>
        </div>
    </div>
</body>
</html>
    """


def generate_confirmation_email_html(data: dict) -> str:
    """Generate HTML email for detailed confirmation after subscription creation (post-approval)"""
    return f"""
<!DOCTYPE html>
<html lang="de">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Bestellbestätigung</title>
    <style>
        * {{ margin: 0; padding: 0; }}
        body {{ 
            font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, 'Helvetica Neue', Arial, sans-serif;
            line-height: 1.6;
            color: #2d3748;
            background-color: #f7fafc;
        }}
        .container {{ 
            max-width: 600px;
            margin: 0 auto;
            background-color: #ffffff;
            border-radius: 8px;
            overflow: hidden;
            box-shadow: 0 2px 4px rgba(0,0,0,0.1);
        }}
        .header {{ 
            background: linear-gradient(135deg, #003366 0%, #0078d4 100%);
            color: white;
            padding: 40px 20px;
            text-align: center;
        }}
        .header h1 {{ 
            font-size: 28px;
            margin-bottom: 8px;
            font-weight: 600;
        }}
        .header p {{ 
            font-size: 14px;
            opacity: 0.95;
        }}
        .content {{ 
            padding: 30px 20px;
            background: linear-gradient(to bottom, #f8fafc 0%, #f0f9ff 100%);
        }}
        .success-banner {{
            background-color: #d4edda;
            border-left: 4px solid #0078d4;
            padding: 16px;
            margin-bottom: 24px;
            border-radius: 4px;
        }}
        .success-banner p {{
            margin: 8px 0;
            color: #155724;
            font-weight: 500;
        }}
        .section {{
            margin-bottom: 28px;
        }}
        .section-title {{
            font-size: 16px;
            font-weight: 600;
            color: #003366;
            padding-bottom: 12px;
            margin-bottom: 16px;
            border-bottom: 2px solid #0078d4;
        }}
        .field {{
            display: flex;
            margin-bottom: 12px;
            padding: 10px;
            background-color: #f0f9ff;
            border-left: 3px solid #0078d4;
            border-radius: 4px;
        }}
        .label {{
            font-weight: 600;
            color: #003366;
            min-width: 160px;
            flex-shrink: 0;
        }}
        .value {{
            color: #2d3748;
            word-break: break-word;
        }}
        .info-box {{
            background-color: #e0f2fe;
            border-left: 4px solid #0078d4;
            padding: 16px;
            margin: 24px 0;
            border-radius: 4px;
        }}
        .info-box p {{
            margin: 8px 0;
            color: #003366;
            font-size: 14px;
        }}
        .info-box strong {{
            color: #003366;
        }}
        .divider {{
            height: 1px;
            background-color: #e2e8f0;
            margin: 20px 0;
        }}
        .footer {{
            background: linear-gradient(to bottom, #f0f9ff, #e0f2fe);
            padding: 20px;
            text-align: center;
            font-size: 12px;
            color: #003366;
            border-top: 2px solid #0078d4;
        }}
        .footer p {{
            margin: 4px 0;
        }}
        @media (max-width: 600px) {{
            .content {{ padding: 20px 15px; }}
            .field {{ flex-direction: column; }}
            .label {{ min-width: auto; margin-bottom: 4px; }}
        }}
    </style>
</head>
<body>
    <div class="container">
        <div class="header">
            <h1>Azure Subscription erstellt</h1>
            <p>Azure Subscription Successfully Created</p>
        </div>
        
        <div class="content">
            <div class="success-banner">
                <p>Ihre Azure Subscription wurde erfolgreich genehmigt und erstellt</p>
                <p>Your Azure subscription has been successfully approved and created</p>
            </div>

            <div class="section">
                <div class="section-title">Subscription-Details</div>
                <div class="field">
                    <span class="label">Subscription ID:</span>
                    <span class="value"><strong>{data.get('subscriptionId', 'N/A')}</strong></span>
                </div>
                <div class="field">
                    <span class="label">Subscription Name:</span>
                    <span class="value"><strong>{data.get('subscriptionName', 'N/A')}</strong></span>
                </div>
                <div class="field">
                    <span class="label">Organisationseinheit:</span>
                    <span class="value">{data.get('orgunit', 'N/A')}</span>
                </div>
                <div class="field">
                    <span class="label">Kostenstelle:</span>
                    <span class="value">{data.get('cost_center', 'N/A')}</span>
                </div>
                <div class="field">
                    <span class="label">Environments:</span>
                    <span class="value">{data.get('environments', 'N/A')}</span>
                </div>
            </div>

            <div class="section">
                <div class="section-title">Verantwortliche Personen</div>
                <div class="field">
                    <span class="label">Antragsteller*in:</span>
                    <span class="value">{data.get('responsible', 'N/A')}</span>
                </div>
                <div class="field">
                    <span class="label">Email:</span>
                    <span class="value">{data.get('responsibleEmail', 'N/A')}</span>
                </div>
                <div class="field">
                    <span class="label">Co-Verantwortliche:</span>
                    <span class="value">{data.get('secondResponsible', 'N/A')}</span>
                </div>
                <div class="field">
                    <span class="label">Email:</span>
                    <span class="value">{data.get('secondResponsibleEmail', 'N/A')}</span>
                </div>
            </div>

            <div class="info-box">
                <p><strong>Genehmigt und aktiviert</strong></p>
                <p>Ihre Subscription ist nun aktiv und bereit zur Nutzung. Sie können sich mit Ihren Azure-Credentials anmelden und die Ressourcen verwenden.</p>
                <p style="margin-top: 12px; font-size: 13px;"><strong>Approved and Activated:</strong> Your subscription is now active and ready to use. You can log in with your Azure credentials and start using the resources.</p>
            </div>

            <div class="divider"></div>
        </div>

        <div class="footer">
            <p><strong>Azure Subscription Ordering System</strong></p>
            <p>Contoso University | IT-Services</p>
            <p style="margin-top: 8px; color: #a0aec0;">Bitte nicht antworten auf diese E-Mail / Please do not reply to this email</p>
        </div>
    </div>
</body>
</html>
    """


def generate_order_received_email_text(data: dict) -> str:
    """Generate text version of 'order received' email"""
    subscription_name = data.get('subscriptionName', 'N/A')
    responsible = data.get('responsible', 'N/A')
    responsible_email = data.get('responsibleEmail', 'N/A')
    orgunit = data.get('orgunit', 'N/A')
    
    return f"""
BESTELLUNG EINGEGANGEN / ORDER RECEIVED
{'=' * 60}

Ihre Bestellung wurde erfolgreich eingegeben
Your order has been successfully received


SUBSCRIPTION-DETAILS
{'-' * 60}

Subscription Name:    {subscription_name}
Organisationseinheit: {orgunit}
Kostenstelle:         {data.get('cost_center', 'N/A')}


ANTRAGSTELLER*IN
{'-' * 60}

Name:  {responsible}
Email: {responsible_email}


NÄCHSTE SCHRITTE / NEXT STEPS
{'-' * 60}

Deutsch:
Ihre Bestellung wird von unserem Cloud-Team überprüft und genehmigt.
Nach Genehmigung werden Sie von uns kontaktiert.

English:
Your order will be reviewed and approved by our Cloud Team.
You will be contacted after approval.


{'-' * 60}

Azure Subscription Ordering System
Contoso University | IT-Services

Bitte nicht antworten auf diese E-Mail
Please do not reply to this email

"""


def generate_confirmation_email_text(data: dict) -> str:
    """Generate text version of confirmation email (post-approval)"""
    subscription_name = data.get('subscriptionName', 'N/A')
    subscription_id = data.get('subscriptionId', 'N/A')
    responsible = data.get('responsible', 'N/A')
    second_responsible = data.get('secondResponsible', 'N/A')
    responsible_email = data.get('responsibleEmail', 'N/A')
    orgunit = data.get('orgunit', 'N/A')
    cost_center = data.get('cost_center', 'N/A')
    environments = data.get('environments', 'N/A')
    
    return f"""
AZURE SUBSCRIPTION AKTIVIERT / SUBSCRIPTION ACTIVATED
{'=' * 60}

Ihre Azure Subscription wurde erfolgreich erstellt und genehmigt
Your Azure subscription has been successfully created and approved


SUBSCRIPTION-DETAILS
{'-' * 60}

Subscription ID:      {subscription_id}
Subscription Name:    {subscription_name}
Organisationseinheit: {orgunit}
Kostenstelle:         {cost_center}
Environments:         {environments}


VERANTWORTLICHE PERSONEN
{'-' * 60}

Antragsteller*in:     {responsible}
Email:                {responsible_email}
Co-Verantwortliche:   {second_responsible}
Email:                {data.get('secondResponsibleEmail', 'N/A')}


STATUS / STATUS
{'-' * 60}

Deutsch:
Ihre Subscription ist nun aktiv und bereit zur Nutzung. Sie können sich 
mit Ihren Azure-Credentials anmelden und die Ressourcen verwenden.

English:
Your subscription is now active and ready to use. You can log in with 
your Azure credentials and start using the resources.


{'-' * 60}

Azure Subscription Ordering System
Contoso University | IT-Services

Bitte nicht antworten auf diese E-Mail
Please do not reply to this email

"""
