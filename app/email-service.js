// Email Service for Azure Subscription Order System
// Sends confirmation and status emails to customers

const nodemailer = require('nodemailer');

class EmailService {
    constructor() {
        // Initialize SMTP configuration from environment variables
        this.smtpConfig = {
            host: process.env.SMTP_HOST || 'smtp.gmail.com',
            port: parseInt(process.env.SMTP_PORT || '587'),
            secure: process.env.SMTP_SECURE === 'true' || false,
            auth: {
                user: process.env.SMTP_USER,
                pass: process.env.SMTP_PASS
            }
        };
        
        this.from = process.env.MAIL_FROM || 'noreply@example.com';
        this.transporter = null;
    }

    /**
     * Initialize email transporter
     */
    async initialize() {
        try {
            this.transporter = nodemailer.createTransport(this.smtpConfig);
            
            // Verify connection
            await this.transporter.verify();
            console.log('✓ Email service initialized successfully');
            return true;
        } catch (error) {
            console.error('✗ Email service initialization failed:', error.message);
            return false;
        }
    }

    /**
     * Send order confirmation email
     * @param {Object} orderData - Order details from Camunda
     */
    async sendOrderConfirmation(orderData) {
        if (!this.transporter) {
            console.warn('⚠️  Email service not initialized, skipping confirmation email');
            return false;
        }

        try {
            const recipients = [orderData.responsibleEmail];
            if (orderData.secondResponsibleEmail) {
                recipients.push(orderData.secondResponsibleEmail);
            }

            const htmlContent = this.generateOrderConfirmationHTML(orderData);

            const mailOptions = {
                from: this.from,
                to: recipients.join(','),
                subject: `[CONFIRMATION] Azure Subscription Order: ${orderData.subscriptionName}`,
                html: htmlContent,
                text: this.generateOrderConfirmationText(orderData)
            };

            const result = await this.transporter.sendMail(mailOptions);
            console.log(`✓ Order confirmation email sent to ${recipients.join(', ')}:`, result.messageId);
            return true;
        } catch (error) {
            console.error('✗ Failed to send order confirmation email:', error.message);
            return false;
        }
    }

    /**
     * Send approval notification email
     * @param {Object} orderData - Order details
     */
    async sendApprovalEmail(orderData) {
        if (!this.transporter) {
            console.warn('⚠️  Email service not initialized, skipping approval email');
            return false;
        }

        try {
            const recipients = [orderData.responsibleEmail];
            if (orderData.secondResponsibleEmail) {
                recipients.push(orderData.secondResponsibleEmail);
            }

            const htmlContent = this.generateApprovalHTML(orderData);

            const mailOptions = {
                from: this.from,
                to: recipients.join(','),
                subject: `[APPROVED ✅] Azure Subscription: ${orderData.subscriptionName}`,
                html: htmlContent,
                text: this.generateApprovalText(orderData)
            };

            const result = await this.transporter.sendMail(mailOptions);
            console.log(`✓ Approval email sent to ${recipients.join(', ')}:`, result.messageId);
            return true;
        } catch (error) {
            console.error('✗ Failed to send approval email:', error.message);
            return false;
        }
    }

    /**
     * Send rejection notification email
     * @param {Object} orderData - Order details including rejectionReason
     */
    async sendRejectionEmail(orderData) {
        if (!this.transporter) {
            console.warn('⚠️  Email service not initialized, skipping rejection email');
            return false;
        }

        try {
            const recipients = [orderData.responsibleEmail];
            if (orderData.secondResponsibleEmail) {
                recipients.push(orderData.secondResponsibleEmail);
            }

            const htmlContent = this.generateRejectionHTML(orderData);

            const mailOptions = {
                from: this.from,
                to: recipients.join(','),
                subject: `[REJECTED ❌] Azure Subscription Request: ${orderData.subscriptionName}`,
                html: htmlContent,
                text: this.generateRejectionText(orderData)
            };

            const result = await this.transporter.sendMail(mailOptions);
            console.log(`✓ Rejection email sent to ${recipients.join(', ')}:`, result.messageId);
            return true;
        } catch (error) {
            console.error('✗ Failed to send rejection email:', error.message);
            return false;
        }
    }

    /**
     * Generate HTML for order confirmation email
     */
    generateOrderConfirmationHTML(data) {
        return `
<!DOCTYPE html>
<html lang="de">
<head>
    <meta charset="UTF-8">
    <style>
        body { font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif; line-height: 1.6; color: #333; }
        .container { max-width: 600px; margin: 0 auto; padding: 20px; }
        .header { background: linear-gradient(135deg, #003366 0%, #0078D4 100%); color: white; padding: 30px; border-radius: 8px 8px 0 0; text-align: center; }
        .header h1 { margin: 0; font-size: 24px; }
        .content { background: #f9f9f9; padding: 30px; border: 1px solid #e0e0e0; }
        .section { margin-bottom: 20px; }
        .section-title { font-weight: bold; color: #003366; border-bottom: 2px solid #0078D4; padding-bottom: 10px; margin-bottom: 15px; }
        .field { margin: 10px 0; }
        .label { font-weight: bold; color: #003366; }
        .value { margin-left: 10px; }
        .badge { display: inline-block; padding: 5px 10px; border-radius: 4px; font-size: 12px; font-weight: bold; }
        .badge-info { background: #E7F3FF; color: #003366; }
        .footer { background: #f0f0f0; padding: 20px; text-align: center; font-size: 12px; color: #666; border-radius: 0 0 8px 8px; }
        .success-banner { background: #D4EDDA; border-left: 4px solid #28a745; padding: 15px; margin-bottom: 20px; border-radius: 4px; }
        .success-banner p { margin: 0; color: #155724; font-weight: bold; }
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
                    <span class="value"><strong>${data.subscriptionName}</strong></span>
                </div>
                <div class="field">
                    <span class="label">Project/Vorhaben:</span>
                    <span class="value">${data.projectName}</span>
                </div>
                <div class="field">
                    <span class="label">Subscription Type:</span>
                    <span class="value">${data.subscriptionType}</span>
                </div>
                <div class="field">
                    <span class="label">Workload:</span>
                    <span class="value">${data.workload}</span>
                </div>
                <div class="field">
                    <span class="label">Environments:</span>
                    <span class="value">
                        ${data.environments.split(',').map(env => `<span class="badge badge-info">${env.trim()}</span>`).join(' ')}
                    </span>
                </div>
            </div>

            <div class="section">
                <div class="section-title">Requester Details</div>
                <div class="field">
                    <span class="label">Responsible Person:</span>
                    <span class="value">${data.responsible}</span>
                </div>
                <div class="field">
                    <span class="label">Email:</span>
                    <span class="value">${data.responsibleEmail}</span>
                </div>
                ${data.secondResponsible ? `
                <div class="field">
                    <span class="label">Second Responsible Person:</span>
                    <span class="value">${data.secondResponsible}</span>
                </div>
                <div class="field">
                    <span class="label">Second Email:</span>
                    <span class="value">${data.secondResponsibleEmail}</span>
                </div>
                ` : ''}
            </div>

            <div class="section">
                <div class="section-title">Organization Details</div>
                <div class="field">
                    <span class="label">Organizational Unit:</span>
                    <span class="value">${data.orgunit}</span>
                </div>
                <div class="field">
                    <span class="label">Cost Center:</span>
                    <span class="value">${data.cost_center}</span>
                </div>
            </div>

            <div class="section" style="background: #FFF3CD; border-left: 4px solid #FFC107; padding: 15px; border-radius: 4px; margin-top: 20px;">
                <p style="margin: 0; color: #856404;"><strong>⏳ Nächste Schritte / Next Steps:</strong></p>
                <p style="margin: 5px 0 0 0; color: #856404; font-size: 14px;">
                    Ihre Bestellung wird von unserem Cloud-Team überprüft und genehmigt. Sie erhalten eine weitere Benachrichtigung, sobald die Subscription erstellt wird.
                    <br><br>
                    Your order will be reviewed and approved by our Cloud Team. You will receive a notification once the subscription is created.
                </p>
            </div>
        </div>

        <div class="footer">
            <p>Azure Subscription Ordering System - Contoso University</p>
            <p>Bitte nicht antworten auf diese Email / Please do not reply to this email</p>
            <p style="margin-top: 10px; color: #999;">Order ID: ${data.processInstanceId || 'N/A'}</p>
        </div>
    </div>
</body>
</html>
        `;
    }

    generateOrderConfirmationText(data) {
        return `
BESTELLBESTÄTIGUNG / ORDER CONFIRMATION
======================================

Subscription Name: ${data.subscriptionName}
Project/Vorhaben: ${data.projectName}
Subscription Type: ${data.subscriptionType}
Workload: ${data.workload}
Environments: ${data.environments}

REQUESTER DETAILS
-----------------
Responsible Person: ${data.responsible}
Email: ${data.responsibleEmail}
${data.secondResponsible ? `Second Responsible: ${data.secondResponsible}\nSecond Email: ${data.secondResponsibleEmail}\n` : ''}

ORGANIZATION
------------
Organizational Unit: ${data.orgunit}
Cost Center: ${data.cost_center}

NEXT STEPS
----------
Ihre Bestellung wird von unserem Cloud-Team überprüft und genehmigt.
Your order will be reviewed and approved by our Cloud Team.

Azure Subscription Ordering System - Contoso University
Bitte nicht antworten auf diese Email / Please do not reply to this email
        `;
    }

    generateApprovalHTML(data) {
        return `
<!DOCTYPE html>
<html lang="de">
<head>
    <meta charset="UTF-8">
    <style>
        body { font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif; line-height: 1.6; color: #333; }
        .container { max-width: 600px; margin: 0 auto; padding: 20px; }
        .header { background: linear-gradient(135deg, #28a745 0%, #20c997 100%); color: white; padding: 30px; border-radius: 8px 8px 0 0; text-align: center; }
        .header h1 { margin: 0; font-size: 28px; }
        .content { background: #f9f9f9; padding: 30px; border: 1px solid #e0e0e0; }
        .section { margin-bottom: 20px; }
        .section-title { font-weight: bold; color: #28a745; border-bottom: 2px solid #28a745; padding-bottom: 10px; margin-bottom: 15px; }
        .field { margin: 10px 0; }
        .label { font-weight: bold; }
        .success-banner { background: #D4EDDA; border-left: 4px solid #28a745; padding: 15px; margin-bottom: 20px; border-radius: 4px; }
        .success-banner p { margin: 0; color: #155724; font-weight: bold; font-size: 16px; }
        .footer { background: #f0f0f0; padding: 20px; text-align: center; font-size: 12px; color: #666; border-radius: 0 0 8px 8px; }
    </style>
</head>
<body>
    <div class="container">
        <div class="header">
            <h1>✅ GENEHMIGT / APPROVED</h1>
        </div>
        
        <div class="content">
            <div class="success-banner">
                <p>Ihre Subscription-Anfrage wurde genehmigt!</p>
                <p>Your subscription request has been approved!</p>
            </div>

            <div class="section">
                <div class="section-title">Subscription Details</div>
                <div class="field"><strong>Subscription Name:</strong> ${data.subscriptionName}</div>
                <div class="field"><strong>Project:</strong> ${data.projectName}</div>
                <div class="field"><strong>Environments:</strong> ${data.environments}</div>
            </div>

            <div class="section" style="background: #D4EDDA; border-left: 4px solid #28a745; padding: 15px; border-radius: 4px;">
                <p style="margin: 0; color: #155724;"><strong>ℹ️ Status Update:</strong></p>
                <p style="margin: 10px 0 0 0; color: #155724;">
                    Die Subscription wird jetzt automatisch erstellt. Sie erhalten eine weitere Benachrichtigung, sobald sie verfügbar ist.
                    <br><br>
                    The subscription is now being created automatically. You will receive another notification once it is available.
                </p>
            </div>
        </div>

        <div class="footer">
            <p>Azure Subscription Ordering System - Contoso University</p>
        </div>
    </div>
</body>
</html>
        `;
    }

    generateApprovalText(data) {
        return `
GENEHMIGT / APPROVED
====================

Ihre Subscription-Anfrage wurde genehmigt!
Your subscription request has been approved!

Subscription Name: ${data.subscriptionName}
Project: ${data.projectName}
Environments: ${data.environments}

Die Subscription wird jetzt automatisch erstellt.
The subscription is now being created automatically.

Azure Subscription Ordering System - Contoso University
        `;
    }

    generateRejectionHTML(data) {
        return `
<!DOCTYPE html>
<html lang="de">
<head>
    <meta charset="UTF-8">
    <style>
        body { font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif; line-height: 1.6; color: #333; }
        .container { max-width: 600px; margin: 0 auto; padding: 20px; }
        .header { background: linear-gradient(135deg, #DC3545 0%, #E74C3C 100%); color: white; padding: 30px; border-radius: 8px 8px 0 0; text-align: center; }
        .header h1 { margin: 0; font-size: 28px; }
        .content { background: #f9f9f9; padding: 30px; border: 1px solid #e0e0e0; }
        .section { margin-bottom: 20px; }
        .warning-banner { background: #F8D7DA; border-left: 4px solid #DC3545; padding: 15px; margin-bottom: 20px; border-radius: 4px; }
        .warning-banner p { margin: 0; color: #721C24; font-weight: bold; }
        .reason-box { background: #FFF3CD; border-left: 4px solid #FFC107; padding: 15px; border-radius: 4px; margin-bottom: 20px; }
        .reason-box p { margin: 0; color: #856404; }
        .footer { background: #f0f0f0; padding: 20px; text-align: center; font-size: 12px; color: #666; border-radius: 0 0 8px 8px; }
    </style>
</head>
<body>
    <div class="container">
        <div class="header">
            <h1>❌ ABGELEHNT / REJECTED</h1>
        </div>
        
        <div class="content">
            <div class="warning-banner">
                <p>Ihre Subscription-Anfrage wurde abgelehnt</p>
                <p>Your subscription request has been rejected</p>
            </div>

            <div class="section">
                <strong>Subscription Name:</strong> ${data.subscriptionName}
            </div>

            ${data.rejectionReason ? `
            <div class="reason-box">
                <p><strong>Ablehnungsgrund / Rejection Reason:</strong></p>
                <p>${data.rejectionReason}</p>
            </div>
            ` : ''}

            <div class="section" style="background: #E7F3FF; border-left: 4px solid #0078D4; padding: 15px; border-radius: 4px;">
                <p style="margin: 0; color: #004085;"><strong>ℹ️ Weitere Informationen:</strong></p>
                <p style="margin: 10px 0 0 0; color: #004085;">
                    Bitte kontaktieren Sie unser Cloud-Team für weitere Informationen.
                    <br><br>
                    Please contact our Cloud Team for more information.
                </p>
            </div>
        </div>

        <div class="footer">
            <p>Azure Subscription Ordering System - Contoso University</p>
        </div>
    </div>
</body>
</html>
        `;
    }

    generateRejectionText(data) {
        return `
ABGELEHNT / REJECTED
====================

Ihre Subscription-Anfrage wurde abgelehnt
Your subscription request has been rejected

Subscription Name: ${data.subscriptionName}

${data.rejectionReason ? `Ablehnungsgrund / Rejection Reason:\n${data.rejectionReason}\n\n` : ''}

Bitte kontaktieren Sie unser Cloud-Team für weitere Informationen.
Please contact our Cloud Team for more information.

Azure Subscription Ordering System - Contoso University
        `;
    }
}

module.exports = EmailService;
