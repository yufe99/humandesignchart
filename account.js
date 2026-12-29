// Header auth state + checkout buttons + account page + report unlock.
// Buttons carry data-buy="report|monthly|yearly" (+data-kind). They stay
// disabled with an honest label until /api/pay/status says ready and
// Google sign-in is configured; then: signed out -> Google login first,
// signed in -> Waffo checkout session -> redirect.
(function () {
  var status = null, me = null;
  function el(sel) { return document.querySelector(sel); }
  function els(sel) { return Array.prototype.slice.call(document.querySelectorAll(sel)); }
  function label(btn, text) { btn.textContent = text; }
  function refreshButtons() {
    els("[data-buy]").forEach(function (btn) {
      var plan = btn.getAttribute("data-buy");
      var base = btn.getAttribute("data-label") || btn.textContent;
      btn.setAttribute("data-label", base);
      if (!status || !status.sign_in_ready) { btn.disabled = true; label(btn, "Sign-in opening soon"); return; }
      if (!status.ready) { btn.disabled = true; label(btn, status.test_mode ? "Checkout in test setup" : "Checkout opening soon"); return; }
      btn.disabled = false;
      label(btn, me && me.signedIn ? base : base + " — sign in with Google");
    });
    var note = el("[data-pay-note]");
    if (note && status) {
      note.textContent = !status.sign_in_ready
        ? "Google sign-in is being connected; checkout opens right after. No money is taken yet — the free chart and previews stay free."
        : !status.ready
          ? (status.test_mode ? "Checkout is in test mode (owner verification). No real payment is taken yet." : "Checkout is being finished. No money is taken yet.")
          : (status.test_mode ? "Test mode: checkout is open for owner verification only." : "Secure checkout by Waffo. Cancel anytime from your account page — access continues to the end of the paid period.");
    }
  }
  function buy(plan, kind) {
    if (!me || !me.signedIn) {
      location.href = "/api/auth/google/start?returnTo=" + encodeURIComponent(location.pathname);
      return;
    }
    fetch("/api/waffo/checkout", {
      method: "POST", headers: { "content-type": "application/json" },
      body: JSON.stringify({ plan: plan, kind: kind || undefined }),
    }).then(function (r) { return r.json(); }).then(function (d) {
      if (d.checkout_url) location.href = d.checkout_url;
      else if (d.error === "auth_required") location.href = "/api/auth/google/start?returnTo=" + encodeURIComponent(location.pathname);
      else alert("Checkout is not ready yet (" + (d.error || "unknown") + "). Email hello@humandesignchart.online and we will help.");
    }).catch(function () { alert("Network error — please retry."); });
  }
  function headerAuth() {
    var slot = el("#auth-slot");
    if (!slot) return;
    if (me && me.signedIn) {
      var u = me.user || me;
      slot.innerHTML = '<a href="/account/">' + (u.picture ? '<img class="avatar" src="' + u.picture + '" alt="">' : "") +
        (u.name || u.email) + ' · <b>' + u.plan_label + "</b></a>";
    } else if (status && status.sign_in_ready) {
      var signInLabels={es:'Iniciar sesión',pt:'Entrar',de:'Anmelden',fr:'Se connecter',it:'Accedi',nl:'Inloggen',pl:'Zaloguj się'};
      var lg=(document.documentElement.lang||'en').slice(0,2);
      slot.innerHTML = '<a href="/api/auth/google/start?returnTo=' + encodeURIComponent(location.pathname) + '">' + (signInLabels[lg]||'Sign in') + '</a>';
    } else {
      slot.innerHTML = '<a href="/account/">Account</a>';
    }
  }
  function accountPage() {
    var box = el("#account-box");
    if (!box) return;
    if (!me || !me.signedIn) {
      box.innerHTML = status && status.sign_in_ready
        ? '<p>Sign in with Google to see your plan, report unlocks and expiry.</p><p><a class="cta" href="/api/auth/google/start?returnTo=/account/">Sign in with Google</a></p>'
        : "<p>Google sign-in is being connected. Your free chart and previews need no account. Questions: hello@humandesignchart.online</p>";
      return;
    }
    var u = me.user || me;
    var until = u.pro_active ? new Date(u.pro_until).toLocaleDateString() : "";
    var mailto = "mailto:hello@humandesignchart.online?subject=" + encodeURIComponent("Cancel Pro") +
      "&body=" + encodeURIComponent("Please cancel my Pro subscription.\nAccount email: " + u.email +
        "\nPlan: " + u.plan_label + (until ? "\nCurrent period ends: " + until : "") +
        "\nI understand access continues to the end of the paid period.");
    var cancelHtml = "";
    if (u.pro_active && u.cancel_at_period_end) {
      cancelHtml = "<p><b>Cancellation scheduled.</b> Pro stays active until " + until +
        " and will not renew. Changed your mind? Email <a href=\"mailto:hello@humandesignchart.online?subject=" +
        encodeURIComponent("Resume Pro") + "\">hello@humandesignchart.online</a> before that date.</p>";
    } else if (u.pro_active) {
      cancelHtml = '<p><button type="button" id="cancel-pro">Cancel Pro subscription</button></p>' +
        '<p class="fine" id="cancel-note">Cancelling stops the next renewal; Pro access continues until ' + until +
        '. Prefer email? <a href="' + mailto + '">Send a prefilled cancellation email</a> ' +
        "(subject: Cancel Pro, from your account email, at least 24 hours before renewal).</p>";
    }
    var unlocked = (u.reports_unlocked || []).map(function (r) { return r.kind; }).join(", ") || "none yet";
    box.innerHTML =
      "<p>Signed in as <b>" + u.email + "</b></p>" +
      "<p>Plan: <b>" + u.plan_label + "</b>" +
      (u.pro_active ? " · " + (u.cancel_at_period_end ? "expires " : "renews ") + until + " (" + u.pro_days_left + " days left) · auto-renew " + (u.auto_renew ? "on" : "off") : "") + "</p>" +
      cancelHtml +
      "<p>Full reports unlocked: <b>" + u.reports_unlocked_count + "</b> (" + unlocked + ")" +
      (u.usage && u.usage.unlimited_reports ? " · Pro: unlimited full reports while active" : "") + "</p>" +
      '<p><a class="cta" href="/pricing/">Plans &amp; reports</a> <a href="/api/auth/logout">Sign out</a></p>' +
      (new URLSearchParams(location.search).get("waffo_success")
        ? '<p class="fine">Payment received — if your plan has not updated yet, wait a minute and reload (webhook confirmation).</p>' : "");
    var btn = el("#cancel-pro");
    if (btn) btn.addEventListener("click", function () {
      if (!confirm("Cancel Pro? You keep full Pro access until " + until + " and will not be charged again. This does not refund the current period.")) return;
      btn.disabled = true; btn.textContent = "Cancelling…";
      fetch("/api/pay/cancel", { method: "POST", headers: { "content-type": "application/json" }, body: "{}" })
        .then(function (r) { return r.json().then(function (d) { return { ok: r.ok, d: d }; }); })
        .then(function (res) {
          var note = el("#cancel-note");
          if (res.ok && res.d.ok) {
            btn.remove();
            if (note) note.innerHTML = "<b>Cancelled.</b> Pro stays active until " + until + " and will not renew. Reload the page to see the updated plan.";
          } else {
            btn.disabled = false; btn.textContent = "Cancel Pro subscription";
            if (note) note.innerHTML = "Online cancellation could not be completed (" + (res.d.error || "error") +
              '). Please <a href="' + mailto + '">send the prefilled cancellation email</a> instead — ' +
              "subject Cancel Pro, from your account email, at least 24 hours before renewal. Access continues to " + until + ".";
          }
        }).catch(function () {
          btn.disabled = false; btn.textContent = "Cancel Pro subscription";
          var note = el("#cancel-note");
          if (note) note.innerHTML = 'Network error. Please retry, or <a href="' + mailto + '">send the prefilled cancellation email</a> (subject: Cancel Pro).';
        });
    });
  }
  // Report unlock: locked sections carry data-report-kind; when entitled,
  // reveal the full-report area (interpretation generated from the preview
  // result already on the page) and hide the buy box.
  function reportUnlock() {
    els("[data-report-kind]").forEach(function (section) {
      var kind = section.getAttribute("data-report-kind");
      if (!me || !me.signedIn) return;
      fetch("/api/report/access?kind=" + encodeURIComponent(kind))
        .then(function (r) { return r.json(); })
        .then(function (d) {
          if (!d.unlocked) return;
          section.classList.add("unlocked");
          var body = section.querySelector(".locked-body");
          if (body) body.style.filter = "none";
          var buyBox = section.querySelector(".buy-box");
          if (buyBox) buyBox.innerHTML = "<p><b>Unlocked on your account.</b> Run the free preview above — your full interpretation is generated from those two charts below the preview.</p>";
          window.__hdUnlocked = window.__hdUnlocked || {};
          window.__hdUnlocked[kind] = true;
          document.dispatchEvent(new CustomEvent("hd-unlocked", { detail: { kind: kind } }));
        }).catch(function () {});
    });
  }
  document.addEventListener("DOMContentLoaded", function () {
    els("[data-buy]").forEach(function (btn) {
      btn.addEventListener("click", function () { buy(btn.getAttribute("data-buy"), btn.getAttribute("data-kind")); });
    });
    Promise.all([
      fetch("/api/pay/status").then(function (r) { return r.json(); }).catch(function () { return null; }),
      fetch("/api/auth/me").then(function (r) { return r.json(); }).catch(function () { return null; }),
    ]).then(function (res) {
      status = res[0]; me = res[1];
      headerAuth(); refreshButtons(); accountPage(); reportUnlock();
    });
  });
})();
