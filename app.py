from flask import Flask, request, jsonify, render_template, session, redirect, url_for

app = Flask(__name__)
app.secret_key = "supersecretkey123"

# Simulated employee database
employees = {
    "1": {
        "id": "1",
        "name": "Arjun Mehta",
        "role": "System Administrator",
        "department": "IT Infrastructure",
        "email": "arjun.mehta@nexacorp.internal",
        "salary": "AED 28,500/month",
        "access_level": "ADMIN",
        "nda_signed": True,
        "flag": "CTF{IDOR_unauthenticated_object_reference_CVE_style}",
        "notes": "Has root access to all production servers. SSH key stored in /home/arjun/.ssh/id_rsa"
    },
    "2": {
        "id": "2",
        "name": "Sara Al Mansoori",
        "role": "Junior Analyst",
        "department": "Security Operations",
        "email": "sara.almansoori@nexacorp.internal",
        "salary": "AED 9,200/month",
        "access_level": "L1",
        "nda_signed": True,
        "notes": "New hire. Limited dashboard access only."
    },
    "3": {
        "id": "3",
        "name": "Kevin Osei",
        "role": "Finance Manager",
        "department": "Finance",
        "email": "kevin.osei@nexacorp.internal",
        "salary": "AED 22,000/month",
        "access_level": "L2",
        "nda_signed": True,
        "notes": "Authorized for payroll exports. 2FA not yet enabled."
    },
    "4": {
        "id": "4",
        "name": "Priya Nair",
        "role": "DevOps Engineer",
        "department": "Engineering",
        "email": "priya.nair@nexacorp.internal",
        "salary": "AED 19,800/month",
        "access_level": "L2",
        "nda_signed": True,
        "notes": "Has AWS console access. Manages CI/CD pipelines."
    }
}

@app.route("/")
def index():
    # Always logged in as Sara (user 2) — the low-privilege employee
    return render_template("index.html", user=employees["2"])

@app.route("/dashboard")
def dashboard():
    return render_template("dashboard.html", user=employees["2"])

# VULNERABLE ENDPOINT — no auth check on user_id
@app.route("/api/employee/<user_id>")
def get_employee(user_id):
    employee = employees.get(user_id)
    if employee:
        return jsonify(employee)
    return jsonify({"error": "Employee not found"}), 404

@app.route("/profile")
def profile():
    return render_template("profile.html", user=employees["2"])

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=False)

