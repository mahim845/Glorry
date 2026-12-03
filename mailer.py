import smtplib
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart
from flask import Blueprint, request, jsonify

# 🔑 Google SMTP Credentials
GMAIL_ADDRESS = "gxhostingpanel@gmail.com"
GMAIL_APP_PASS = "wfnmhollpfcbqquu"

mailer_bp = Blueprint('mailer', __name__)

def send_smtp_email(to_email, otp_code, purpose="Registration"):
    try:
        formatted_otp = " ".join(str(otp_code))

        msg = MIMEMultipart("alternative")
        msg["Subject"] = f"GX HOSTING - Your OTP Code [{otp_code}]"
        msg["From"] = f"GX HOSTING PANEL <{GMAIL_ADDRESS}>"
        msg["To"] = to_email

        html_content = f"""
        <!DOCTYPE html>
        <html>
        <body style="margin:0;padding:24px 10px;background:#030611;font-family:Arial,sans-serif;">
          <table border="0" cellpadding="0" cellspacing="0" width="100%" style="max-width:460px;margin:0 auto;background:#060a17;border:1px solid #132247;border-radius:24px;overflow:hidden;box-shadow:0 20px 50px rgba(0,0,0,0.8);">
            <tr>
              <td align="center" style="padding:28px 20px 10px;">
                <div style="font-size:28px;font-weight:900;color:#00f2fe;letter-spacing:1px;">GX HOSTING</div>
                <div style="font-size:10px;font-weight:800;color:#94a3b8;letter-spacing:2px;margin-top:2px;">• {purpose.upper()} NODE •</div>
              </td>
            </tr>
            <tr>
              <td align="center" style="padding:10px 24px;">
                <p style="color:#cbd5e1;font-size:13.5px;margin:0 0 16px;">Your verification OTP code is:</p>
                <div style="background:#000;border:1.5px solid #00f2fe;border-radius:14px;padding:16px;box-shadow:0 0 20px rgba(0,242,254,0.25);">
                  <div style="font-family:monospace;font-size:32px;font-weight:900;color:#ffffff;letter-spacing:8px;">{formatted_otp}</div>
                </div>
                <p style="color:#94a3b8;font-size:11.5px;margin-top:14px;">⏱️ Valid for 5 minutes. Do not share this code.</p>
              </td>
            </tr>
          </table>
        </body>
        </html>
        """
        msg.attach(MIMEText(html_content, "html"))

        # Gmail SSL Server 465
        server = smtplib.SMTP_SSL("smtp.gmail.com", 465, timeout=10)
        server.login(GMAIL_ADDRESS, GMAIL_APP_PASS)
        server.sendmail(GMAIL_ADDRESS, to_email, msg.as_string())
        server.quit()
        return True, "OTP sent to your Gmail inbox/spam!"
    except Exception as e:
        return False, f"Mail error: {str(e)}"

@mailer_bp.route("/send_google_otp", methods=["POST"])
def api_send_otp():
    try:
        data = request.get_json(force=True, silent=True) or request.form
        email = data.get("email")
        otp_code = data.get("otp_code")
        purpose = data.get("purpose", "Verification")

        if not email or not otp_code:
            return jsonify(ok=False, msg="Email and OTP are required.")

        ok, msg = send_smtp_email(email, otp_code, purpose)
        return jsonify(ok=ok, msg=msg)
    except Exception as err:
        return jsonify(ok=False, msg=str(err))
