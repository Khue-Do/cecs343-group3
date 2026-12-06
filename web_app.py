"""Flask routes for the ticketing features; app.py remains unchanged."""

from datetime import date
from decimal import Decimal, InvalidOperation
import os
import secrets
import sqlite3

from flask import Flask, redirect, render_template_string, request, session, url_for
from markupsafe import escape

from event_organizer_event import EventOrganizerEvent
from order import OrderService
from ticket import TicketPurchaseService
from ticket_purchaser_account import AccountSignup


# Palette: white, navy, teal.
#   navy-900 #0A1F3C  navy-700 #17335C  teal-600 #0E7C7B  teal-700 #0A6463
#   teal-100 #D9F2F0  mist #F4F7FA     line #D5DFEA        ink-muted #4A5D75
_PAGE = """<!doctype html>
<html lang="en"><head><meta charset="utf-8">
<title>{{ title }}</title><style>
:root{
  --white:#fff;--mist:#f4f7fa;--line:#d5dfea;
  --navy:#0a1f3c;--navy-2:#17335c;--muted:#4a5d75;
  --teal:#0e7c7b;--teal-dark:#0a6463;--teal-soft:#d9f2f0;
  --danger:#9b1c1c;--danger-soft:#fdecec;--ok:#0a6463;--ok-soft:#d9f2f0;
  --radius:10px;
}
*{box-sizing:border-box}
body{margin:0;font:1rem/1.6 system-ui,-apple-system,"Segoe UI",Roboto,sans-serif;color:var(--navy);background:var(--mist)}
a{color:var(--teal-dark);text-underline-offset:3px}
a:hover{color:var(--navy)}
a:focus,button:focus,input:focus{outline:3px solid #0e7c7b;outline-offset:2px}
select:focus{outline:3px solid #0e7c7b;outline-offset:2px}
.skip-link{position:absolute;left:-9999px}
.skip-link:focus{left:1rem;top:1rem;background:var(--white);color:var(--navy);padding:.5rem 1rem;border-radius:var(--radius);z-index:10}
.site-header{background:var(--navy);color:var(--white);border-bottom:4px solid var(--teal)}
.site-header .bar{width:60rem;margin:0 auto;padding:.9rem 1.25rem;display:flex;align-items:center;justify-content:space-between;gap:.75rem}
.brand{font-weight:800;font-size:1.2rem;letter-spacing:-.01em;color:var(--white);text-decoration:none}
.brand span{color:#5eead4}
.site-header nav{display:flex;gap:.25rem}
.site-header nav a{color:var(--white);text-decoration:none;padding:.4rem .85rem;border-radius:999px;font-weight:600}
.site-header nav a:hover{background:var(--navy-2);color:var(--white)}
.site-header nav a.cta{background:var(--teal);}
.site-header nav a.cta:hover{background:var(--teal-dark)}
.site-header a:focus{outline-color:#5eead4}
main{width:60rem;margin:0 auto;padding:2rem 1.25rem 4rem}
h1{font-size:1.9rem;line-height:1.2;letter-spacing:-.02em;margin:0 0 1.25rem}
h2{font-size:1.2rem;margin:2rem 0 .75rem;padding-bottom:.4rem;border-bottom:2px solid var(--teal-soft)}
.alert{padding:.8rem 1rem;border-radius:var(--radius);border-left:5px solid;margin:0 0 1.25rem;font-weight:600}
.alert.error{background:var(--danger-soft);color:var(--danger);border-color:var(--danger)}
.alert.success{background:var(--ok-soft);color:var(--ok);border-color:var(--teal)}
.panel,.form,ul.cards>li{background:var(--white);border:1px solid var(--line);border-radius:var(--radius);box-shadow:0 1px 2px rgba(10,31,60,.06)}
.form{padding:1.5rem;width:30rem}
.panel{padding:1.25rem 1.5rem;margin:0 0 1rem}
label{display:block;margin-top:1rem;font-weight:600;font-size:.95rem}
input,select{display:block;width:100%;margin-top:.35rem;font:inherit;color:var(--navy);background:var(--white);border:1.5px solid #9fb2c8;border-radius:8px;padding:.6rem .75rem}
input:hover,select:hover{border-color:var(--navy-2)}
button,.button{font:inherit;font-weight:700;cursor:pointer;display:inline-block;margin-top:1.25rem;padding:.65rem 1.25rem;border:2px solid var(--teal);border-radius:8px;background:var(--teal);color:var(--white);text-decoration:none}
button:hover,.button:hover{background:var(--teal-dark);border-color:var(--teal-dark);color:var(--white)}
.search{display:flex;align-items:flex-end;gap:.75rem;margin-top:2rem;padding:1rem 1.25rem;background:var(--white);border:1px solid var(--line);border-radius:var(--radius)}
.search label{margin:0;flex:1}
.search button{margin:0;background:var(--navy);border-color:var(--navy)}
.search button:hover{background:var(--navy-2);border-color:var(--navy-2)}
.error{color:var(--danger);font-weight:700}
.field-error{display:block;margin-top:.4rem;font-size:.9rem}
.form .error-link,.form+a{display:inline-block;margin-top:.75rem}
ul{padding-left:1.25rem}
ul.cards{list-style:none;padding:0;margin:0;display:grid;gap:1rem}
ul.cards>li{padding:1.25rem 1.5rem}
.buy-form{display:grid;grid-template-columns:1fr 1fr auto;gap:0 1rem;align-items:end;margin-top:.75rem;padding-top:.75rem;border-top:1px solid var(--line)}
.buy-form button{margin-top:1rem}
.empty{padding:2rem;text-align:center;color:var(--muted);background:var(--white);border:1px dashed #9fb2c8;border-radius:var(--radius)}
dl{display:grid;grid-template-columns:max-content 1fr;gap:.6rem 1.5rem;margin:0;padding:1.5rem;background:var(--white);border:1px solid var(--line);border-top:5px solid var(--teal);border-radius:var(--radius)}
dt{color:var(--muted);font-weight:600}
dd{margin:0;font-weight:700}
@media (prefers-reduced-motion:no-preference){button,.button,.site-header nav a,input,select{transition:background-color .15s,border-color .15s}}
</style></head><body>
<a class="skip-link" href="#main">Skip to main content</a>
<header class="site-header"><div class="bar"><a class="brand" href="/events">
<nav aria-label="Main navigation">
<a href="/events">Events</a> <a href="/profile">Profile</a> <a class="cta" href="/login">Log in</a>
</nav></div></header>
<main id="main"><h1>{{ title }}</h1>
{% if message %}<p role="status" aria-live="polite" class="alert {{ 'error' if error else 'success' }}">{{ message }}</p>{% endif %}
{{ body|safe }}</main></body></html>"""

_FORM = (
    '<form method="post" class="form">{fields}'
    '<button type="submit">{submit}</button></form>'
)

_EMAIL_FIELD = (
    '<label for="email">Email</label>'
    '<input id="email" name="email" type="text" inputmode="email" aria-required="true" autocomplete="email">'
)

_DATE_SEARCH = (
    '<form method="get" class="search"><label for="date">Search events by date'
    '<input id="date" name="date" type="date"></label><button>Search</button></form>'
)


def create_app(
    database_path=":memory:",
    *,
    send_email=None,
    payment_processor=None,
    ticket_code_generator=None,
):
    app = Flask(__name__)
    app.secret_key = os.environ.get("TICKETING_SECRET_KEY", "local-development-key-change-before-deployment")
    db = sqlite3.connect(database_path, check_same_thread=False)
    db.row_factory = None
    if send_email is None:
        send_email = lambda to, subject, body: print(f"\n--- email to {to}: {subject} ---\n{body}\n")
    payment_processor = payment_processor or OrderService.approve_card_ending
    events = EventOrganizerEvent(db)
    accounts = AccountSignup(db, send_email, "http://localhost:5000")
    tickets = TicketPurchaseService(db, payment_processor, ticket_code_generator)
    orders = OrderService(db, payment_processor, ticket_code_generator)

    app.extensions["ticketing_db"] = db
    app.extensions["events"] = events
    app.extensions["accounts"] = accounts
    app.extensions["tickets"] = tickets
    app.extensions["orders"] = orders

    def page(title, body="", message=None, error=False, status=200):
        return render_template_string(
            _PAGE, title=title, body=body, message=message, error=error
        ), status

    @app.get("/")
    def home():
        return redirect(url_for("event_list"))

    @app.get("/signup")
    def signup_page():
        body = _FORM.format(fields=_EMAIL_FIELD, submit="Create account")
        return page("Create account", body)

    @app.post("/signup")
    def signup_submit():
        result = accounts.sign_up(request.form.get("email"))
        if "field" in result:
            body = (
                '<form method="post" class="form"><label for="email">Email</label>'
                '<input id="email" name="email" type="text" inputmode="email" aria-required="true" autocomplete="email" '
                'aria-describedby="email-error">'
                f'<span id="email-error" class="error field-error" role="alert">{escape(result["message"])}</span>'
                + (f'<a class="error-link" href="{result["link"]["href"]}">{result["link"]["label"]}</a>' if result.get("link") else "")
                + '<br><button type="submit">Create account</button></form>'
            )
            return page("Create account", body, error=True)
        body = _FORM.format(fields=_EMAIL_FIELD, submit="Create account")
        return page("Create account", body, result["message"])

    @app.get("/verify/<token>")
    def verify_email(token):
        result = accounts.verify_email(token)
        if result.get("email") and result["message"] == "Email verified":
            session["email"] = result["email"]
            return redirect(url_for("home"))
        body = '<form action="/login"><button type="submit">Log in</button></form>' if result.get("link") else ''
        if result.get("button"):
            body += (
                '<form method="post" action="/signup/resend">'
                f'<input type="hidden" name="email" value="{escape(result.get("email", ""))}">'
                '<button type="submit">Send a new link</button></form>'
            )
        return page("Verify email", body, result["message"], error=True)

    @app.route("/signup/resend", methods=["GET", "POST"])
    def resend_verification():
        if request.method == "GET":
            body = _FORM.format(fields=_EMAIL_FIELD, submit="Resend verification email")
            return page("Resend verification email", body)
        result = accounts.resend_verification((request.form.get("email") or "").strip())
        return page("Resend verification email", "", result["message"])

    @app.route("/login", methods=["GET", "POST"])
    def login_page():
        body = _FORM.format(fields=_EMAIL_FIELD, submit="Send log in link")
        if request.method == "GET":
            return page("Log in", body)
        result = accounts.login_link(request.form.get("email"))
        link = result.get("link")
        button = result.get("button")
        if link or button:
            inline = (
                '<form method="post" class="form"><label for="email">Email</label>'
                '<input id="email" name="email" type="text" inputmode="email" aria-required="true" autocomplete="email" '
                'aria-describedby="email-error">'
                f'<span id="email-error" class="error field-error" role="alert">{escape(result["message"])}</span>'
                '<button type="submit">Send log in link</button></form>'
            )
            if link:
                inline += f'<p><a href="{link["href"]}">{link["label"]}</a></p>'
            if button:
                inline += (
                    '<form method="post" action="/signup/resend">'
                    f'<input type="hidden" name="email" value="{escape(request.form.get("email", ""))}">'
                    f'<button type="submit">{button["label"]}</button></form>'
                )
            return page("Log in", inline, error=True)
        return page("Log in", body, result["message"])

    @app.get("/login/<token>")
    def use_login_link(token):
        result = accounts.use_login_link(token)
        if result.get("email"):
            session["email"] = result["email"]
            return redirect(url_for("home"))
        return page("Log in", '<a class="button" href="/login">Send a new log in link</a>', result["message"], True)

    @app.route("/events", methods=["GET"])
    def event_list():
        date_filter = request.args.get("date", "").strip() or None
        try:
            listed = events.list_events(date=date_filter)
        except (sqlite3.Error, TimeoutError):
            return page("Events", "", "Events could not be loaded", True, 503)
        if not listed:
            text = "No events found" if date_filter else "No published events"
            body = f'<p class="empty">{text}</p>'
        else:
            rows = []
            for event in listed:
                checkout_ref = f"ORD-{secrets.token_hex(4).upper()}"
                if event["ticket_price"] is None:
                    rows.append(
                        f'<li>{escape(event["name"])} ({escape(event["date"])}): missing a ticket price</li>'
                    )
                else:
                    rows.append(
                        f'<li>{escape(event["name"])} — {escape(event["date"])} — '
                        f'${event["ticket_price"]:.2f}'
                        f'<form method="post" action="/purchase" class="buy-form">'
                        f'<input type="hidden" name="event_id" value="{escape(event["event_id"])}">'
                        f'<input type="hidden" name="order_ref" value="{checkout_ref}">'
                        f'<div><label for="quantity-{escape(event["event_id"])}">Ticket quantity</label>'
                        f'<input id="quantity-{escape(event["event_id"])}" name="quantity" type="number" min="1" max="4" value="1"></div>'
                        f'<div><label for="last-four-{escape(event["event_id"])}">Payment method ending</label>'
                        f'<input id="last-four-{escape(event["event_id"])}" name="last_four" inputmode="numeric" maxlength="4"></div>'
                        '<div><button type="submit">Buy tickets</button></div></form></li>'
                    )
            body = '<ul class="cards">' + "".join(rows) + "</ul>"
        body += _DATE_SEARCH
        return page("Events", body)

    @app.post("/events/publish")
    def publish_event():
        if not session.get("email"):
            return redirect(url_for("login_page"))
        result = events.publish_event(
            request.form.get("name"),
            request.form.get("date"),
            request.form.get("ticket_price"),
            venue=request.form.get("venue", ""),
            time=request.form.get("time", ""),
            ticket_count=request.form.get("ticket_count"),
        )
        if result["message"] == "Event stored":
            return redirect(url_for("event_list"))
        return page("Publish event", "<a href='/events'>Event list</a>", result["message"], True)

    @app.get("/events/publish")
    def publish_event_form():
        if not session.get("email"):
            return redirect(url_for("login_page"))
        body = _FORM.format(
            fields=(
                '<label for="name">Event name</label><input id="name" name="name" aria-required="true">'
                '<label for="date">Event date</label><input id="date" name="date" type="date" aria-required="true">'
                '<label for="ticket_price">Ticket price</label><input id="ticket_price" name="ticket_price" inputmode="decimal" aria-required="true">'
                '<label for="venue">Venue</label><input id="venue" name="venue">'
                '<label for="time">Time</label><input id="time" name="time">'
                '<label for="ticket_count">Ticket quantity</label><input id="ticket_count" name="ticket_count" type="number" min="1" required aria-required="true">'
            ),
            submit="Publish event",
        )
        return page("Publish event", body)

    @app.post("/purchase")
    def purchase_ticket():
        event_id = request.form.get("event_id", "")
        event = events.get_event(event_id)
        if event is None:
            return page("Purchase tickets", "", "Ticket details unavailable", True, 404)
        quantity = request.form.get("quantity", "1")
        try:
            balance = Decimal(request.form.get("balance", "0"))
        except InvalidOperation:
            balance = Decimal("0")
        method = {"last_four": request.form.get("last_four", ""), "balance": balance}
        seat_values = request.form.getlist("seat") or None
        result = orders.purchase(
            session.get("email", ""), event_id, quantity, method,
            order_ref=request.form.get("order_ref") or None, seats=seat_values
        )
        if result.get("tickets"):
            body = '<ul class="cards">' + "".join(
                f'<li><a href="/tickets/{escape(ticket["code"])}">{escape(ticket["code"])}</a> — '
                f'{escape(ticket["venue"])}, {escape(ticket["date"])}, {escape(ticket["time"])}</li>'
                for ticket in result["tickets"]
            ) + "</ul>"
        else:
            body = ""
        if result.get("detail"):
            body += f'<p>{result["detail"]}</p>'
        return page("Purchase tickets", body, result["message"], result["message"] != "Order confirmed")

    @app.get("/tickets/<code>")
    def ticket_page(code):
        ticket = tickets.get_ticket(session.get("email", ""), code)
        if ticket is None:
            return page("Ticket", "", "Ticket not found", True, 404)
        body = (
            f'<dl><dt>Ticket code</dt><dd>{escape(ticket["code"])}</dd>'
            f'<dt>Event</dt><dd>{escape(ticket["title"])}</dd>'
            f'<dt>Venue</dt><dd>{escape(ticket["venue"])}</dd>'
            f'<dt>Date</dt><dd>{escape(ticket["date"])}</dd>'
            f'<dt>Time</dt><dd>{escape(ticket["time"])}</dd></dl>'
        )
        return page("Your ticket", body)

    @app.get("/profile")
    def profile():
        email = session.get("email")
        if not email:
            return redirect(url_for("login_page"))
        as_of = request.args.get("as_of") or request.args.get("date") or date.today().isoformat()
        owned = orders.tickets_for(email, as_of=as_of)
        event_filter = request.args.get("date")
        try:
            listed = events.list_events(date=event_filter or None)
        except (sqlite3.Error, TimeoutError):
            return page("Profile", "", "Events could not be loaded", True, 503)
        def ticket_items(items):
            return '<ul class="cards">' + "".join(
                f'<li><a href="/tickets/{escape(t["code"])}">{escape(t["code"])}</a> — {escape(t["title"])}</li>'
                for t in items
            ) + "</ul>" if items else '<p class="empty">No tickets</p>'
        body = '<form method="get" action="/events/publish"><button type="submit">Create Event</button></form>'
        body += "<h2>Current tickets</h2>" + ticket_items(owned["current"])
        body += "<h2>Past tickets</h2>" + ticket_items(owned["past"])
        body += "<h2>Event list</h2>"
        body += '<ul class="cards">' + "".join(
            f'<li>{escape(event["name"])} — {escape(event["date"])} — '
            + ("missing a ticket price" if event["ticket_price"] is None else f'${event["ticket_price"]:.2f}')
            + "</li>"
            for event in listed
        ) + "</ul>" if listed else '<p class="empty">No events found</p>'
        body += _DATE_SEARCH
        return page("Your profile", body)

    @app.get("/orders/new")
    def new_order_form():
        body = _FORM.format(
            fields=(
                '<label for="order_ref">Order reference</label><input id="order_ref" name="order_ref">'
                '<label for="event_id">Event ID</label><input id="event_id" name="event_id">'
                '<label for="ticket_title">Ticket selection</label><input id="ticket_title" name="ticket_title">'
                '<label for="quantity">Quantity</label><input id="quantity" name="quantity" type="number" min="1" value="1">'
                '<label for="total">Total</label><input id="total" name="total" inputmode="decimal">'
                '<label for="transaction_ref">Transaction reference</label><input id="transaction_ref" name="transaction_ref">'
                '<label for="status">Payment status</label><select id="status" name="status">'
                '<option value="pending">Pending</option><option value="declined">Declined</option>'
                '<option value="confirmed">Confirmed</option><option value="refunded">Refunded</option>'
                '<option value="expired">Expired</option></select>'
                '<label for="deadline">Payment deadline</label><input id="deadline" name="deadline">'
            ),
            submit="Save order",
        )
        return page("Save order", body)

    @app.route("/orders", methods=["POST"])
    def save_order():
        selections = [{"title": request.form.get("ticket_title", "Ticket"),
                       "quantity": request.form.get("quantity", 1)}]
        status = request.form["status"]
        if status == "declined":
            status = "canceled"
        order = orders.record_order(
            request.form["order_ref"], session.get("email", ""),
            request.form["event_id"], request.form["total"],
            request.form["transaction_ref"], status, selections,
            deadline=request.form.get("deadline") or None,
        )
        return redirect(url_for("order_page", order_ref=order["order_ref"]))

    @app.get("/orders/<order_ref>")
    def order_page(order_ref):
        orders.expire_past_deadlines()
        order = orders.get_order(order_ref)
        if order is None or order["owner_email"] != session.get("email"):
            return page("Order", "", f"Order {order_ref} not found", True, 404)
        status = order["status"].capitalize()
        selections = "<ul>" + "".join(
            f'<li>{escape(item["title"])} × {item["quantity"]}'
            + (f' — Seat {escape(item["seat"])}' if item["seat"] else "")
            + "</li>" for item in order["ticket_selections"]
        ) + "</ul>"
        body = (
            f'<div class="panel"><p>Order {escape(order_ref)} {escape(status)}</p>{selections}'
            f'<p><strong>Total ${order["total"]:.2f}</strong></p>'
            f'<p>Transaction reference {escape(order["transaction_ref"])}</p></div>'
        )
        if order["status"] not in {"canceled", "refunded", "expired"}:
            body += f'<form method="post" action="/orders/{order_ref}/cancel"><button>Cancel order</button></form>'
        return page("Saved order", body)

    @app.post("/orders/<order_ref>/cancel")
    def cancel_order(order_ref):
        result = orders.cancel(session.get("email", ""), order_ref)
        return page("Cancel order", "<a href='/profile'>Profile</a>", result["message"], "not found" in result["message"])

    return app

if __name__ == "__main__":
    create_app("ticketing.sqlite3").run(host="0.0.0.0", debug=False)
