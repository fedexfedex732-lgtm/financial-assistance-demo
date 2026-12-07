from flask import Flask, render_template_string

app = Flask(__name__)

PAGE = """
<!doctype html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>Financial Assistance Demo</title>
  <style>
    * { box-sizing: border-box; }
    body { margin: 0; font-family: Arial, sans-serif; background: #f2f5fa; color: #17243a; }
    header { background: #082b59; color: white; padding: 22px 5%; }
    header h1 { margin: 0; font-size: 25px; }
    header p { margin: 6px 0 0; opacity: .85; }
    .layout { display: flex; min-height: calc(100vh - 82px); }
    nav { width: 205px; background: #0b2850; padding: 22px 14px; color: white; }
    nav a { display: block; color: white; text-decoration: none; padding: 13px 10px; border-radius: 7px; margin-bottom: 5px; }
    nav a:first-child { background: #1267c5; }
    main { flex: 1; max-width: 1150px; padding: 26px; margin: auto; width: 100%; }
    .notice { background: #fff4d6; border: 1px solid #edcf79; padding: 13px 16px; border-radius: 9px; margin-bottom: 20px; }
    .balance { background: linear-gradient(120deg,#0755a5,#087cda); color: white; border-radius: 14px; padding: 26px; }
    .balance small { font-size: 15px; }
    .amount { font-size: clamp(30px,5vw,48px); font-weight: 700; margin: 9px 0; }
    .grid { display: grid; grid-template-columns: repeat(3,minmax(0,1fr)); gap: 16px; margin-top: 18px; }
    .card { background: white; border-radius: 12px; padding: 20px; box-shadow: 0 2px 12px #102b5010; }
    .card h3 { margin-top: 0; }
    footer { text-align: center; padding: 20px; background: #082b59; color: white; font-size: 13px; }
    @media(max-width:700px) {
      .layout { display: block; }
      nav { width: 100%; display: flex; overflow-x: auto; padding: 8px; }
      nav a { white-space: nowrap; margin: 0 3px; }
      main { padding: 16px; }
      .grid { grid-template-columns: 1fr; }
    }
  </style>
</head>
<body>
<header>
  <h1>Financial Assistance Demo</h1>
  <p>Sample dashboard · Not a bank or financial institution</p>
</header>
<div class="layout">
  <nav aria-label="Demo navigation">
    <a href="#dashboard">Dashboard</a>
    <a href="#activity">Sample activity</a>
    <a href="#assistance">Assistance information</a>
  </nav>
  <main id="dashboard">
    <div class="notice"><strong>DEMO ONLY:</strong> All amounts and activity below are fictional examples.
      No real accounts, funds, payments, or withdrawals are available.</div>
    <section class="balance">
      <small>Illustrative balance (not real money)</small>
      <div class="amount">$50,000.00</div>
      <div>Sample display only · No funds are held or verified</div>
    </section>
    <section class="grid">
      <article class="card"><h3>Sample activity</h3><p>Example credit: $50,000.00</p><p>Status: Simulated</p></article>
      <article class="card" id="assistance"><h3>Assistance information</h3><p>This page is a design demonstration. It does not offer grants, loans, or financial assistance.</p></article>
      <article class="card"><h3>Account safety</h3><p>Do not enter banking passwords, card details, or personal financial information on this demo.</p></article>
    </section>
    <section class="card" id="activity" style="margin-top:18px">
      <h3>Recent sample activity</h3>
      <p>Example entry · $50,000.00 · Clearly fictional</p>
    </section>
  </main>
</div>
<footer>Financial Assistance Demo · Fictional demonstration only</footer>
</body>
</html>
"""

@app.route("/")
def home():
    return render_template_string(PAGE)

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)
