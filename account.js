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
          : (status.test_mode ? "Test mode: checkout is open for owner verification only." : "Secure checkout by Waffo. Cancel anytime by email at least 24 hours before renewal.");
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
      slot.innerHTML = '<a href="/api/auth/google/start?returnTo=' + encodeURIComponent(location.pathname) + '">Sign in</a>';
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
    var unlocked = (u.reports_unlocked || []).map(function (r) { return r.kind; }).join(", ") || "none yet";
    box.innerHTML =
      "<p>Signed in as <b>" + u.email + "</b></p>" +
      "<p>Plan: <b>" + u.plan_label + "</b>" +
      (u.pro_active ? " · renews / expires " + new Date(u.pro_until).toLocaleDateString() + " (" + u.pro_days_left + " days left) · auto-renew on, cancel by email 24h before renewal" : "") + "</p>" +
      "<p>Full reports unlocked: <b>" + u.reports_unlocked_count + "</b> (" + unlocked + ")" +
      (u.usage && u.usage.unlimited_reports ? " · Pro: unlimited full reports while active" : "") + "</p>" +
      '<p><a class="cta" href="/pricing/">Plans &amp; reports</a> <a href="/api/auth/logout">Sign out</a></p>' +
      (new URLSearchParams(location.search).get("waffo_success")
        ? '<p class="fine">Payment received — if your plan has not updated yet, wait a minute and reload (webhook confirmation).</p>' : "");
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
