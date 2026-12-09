/**
 * PARAMETRIC LABS — Serverless Contact & Quote Submission Handler
 * Compatible with Vercel Serverless Functions, Netlify Functions, or Node.js
 *
 * Environment Variables Required:
 *   EMAIL_RECIPIENT = hello@parametriclabs.com.au (default)
 *   SMTP_HOST       = smtp.your-provider.com
 *   SMTP_PORT       = 587
 *   SMTP_USER       = your-smtp-username
 *   SMTP_PASS       = your-smtp-password
 */

const nodemailer = require("nodemailer");

module.exports = async function handler(req, res) {
  // Only accept POST requests
  if (req.method !== "POST") {
    res.setHeader("Allow", ["POST"]);
    return res.status(405).json({ error: "Method not allowed. Use POST." });
  }

  try {
    const { name, email, phone, service, brief } = req.body || {};

    // 1. Server-Side Validation
    if (!name || !email || !service || !brief) {
      return res.status(400).json({ error: "Missing required fields: name, email, service, and brief are mandatory." });
    }

    const emailRegex = /^[^\s@]+@[^\s@]+\.[^\s@]+$/;
    if (!emailRegex.test(email)) {
      return res.status(400).json({ error: "Invalid email address format." });
    }

    const recipient = process.env.EMAIL_RECIPIENT || "hello@parametriclabs.com.au";

    // 2. Check for configured SMTP / Email credentials
    if (!process.env.SMTP_HOST || !process.env.SMTP_USER || !process.env.SMTP_PASS) {
      console.warn("SMTP environment variables not configured. Server running in demo mode.");
      return res.status(503).json({
        status: "demo_mode",
        message: "Email delivery backend is not yet configured with live SMTP credentials.",
        recipient: recipient
      });
    }

    // 3. Configure Transporter
    const transporter = nodemailer.createTransport({
      host: process.env.SMTP_HOST,
      port: parseInt(process.env.SMTP_PORT || "587", 10),
      secure: process.env.SMTP_PORT === "465",
      auth: {
        user: process.env.SMTP_USER,
        pass: process.env.SMTP_PASS
      }
    });

    // 4. Send Email
    const mailOptions = {
      from: `"Parametric Labs Quote Form" <${process.env.SMTP_USER}>`,
      to: recipient,
      replyTo: `"${name}" <${email}>`,
      subject: `[New Project Quote Request] ${service} — ${name}`,
      text: `
New project inquiry received via parametriclabs.com.au:

Full Name: ${name}
Email Address: ${email}
Phone / WhatsApp: ${phone || "Not provided"}
Service Required: ${service}

Project Brief & Tolerances:
${brief}

---
Submitted at: ${new Date().toISOString()}
Origin: Parametric Labs Website
      `,
      html: `
        <div style="font-family: Arial, sans-serif; line-height: 1.6; color: #0B2545;">
          <h2 style="color: #1B5E8C; border-bottom: 2px solid #13A89E; padding-bottom: 8px;">New Quote Request — Parametric Labs</h2>
          <p><strong>Full Name:</strong> ${name}</p>
          <p><strong>Email Address:</strong> <a href="mailto:${email}">${email}</a></p>
          <p><strong>Phone / WhatsApp:</strong> ${phone || "Not provided"}</p>
          <p><strong>Service Selected:</strong> <span style="background: #EAF6F9; padding: 3px 8px; border-radius: 4px; font-weight: bold;">${service}</span></p>
          <h3 style="color: #0B2545; margin-top: 20px;">Project Brief &amp; Specifications:</h3>
          <div style="background: #F4FAFC; border-left: 4px solid #1B5E8C; padding: 12px 16px; white-space: pre-wrap;">${brief}</div>
          <hr style="margin-top: 30px; border: none; border-top: 1px solid #DCEAF0;">
          <p style="font-size: 12px; color: #7A9CB5;">Parametric Labs &bull; Unit 6, 4-6 Lee Place, Noranda, WA 6062 &bull; +61 493 514 959</p>
        </div>
      `
    };

    await transporter.sendMail(mailOptions);

    return res.status(200).json({
      status: "success",
      message: `Quote request successfully sent to ${recipient}.`
    });
  } catch (error) {
    console.error("Error sending email:", error);
    return res.status(500).json({ error: "Failed to deliver submission email. Please try again or contact directly." });
  }
};

