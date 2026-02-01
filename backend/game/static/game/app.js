// ================= CONFIG =================
const API_BASE = "/game/";

// ---------------- CSRF HELPER ----------------
function getCookie(name) {
    let cookieValue = null;
    if (document.cookie && document.cookie !== "") {
        const cookies = document.cookie.split(";");
        for (let i = 0; i < cookies.length; i++) {
            const cookie = cookies[i].trim();
            if (cookie.substring(0, name.length + 1) === (name + "=")) {
                cookieValue = decodeURIComponent(cookie.substring(name.length + 1));
                break;
            }
        }
    }
    return cookieValue;
}

// --- LOGIN/SIGNUP LOGIC ---
if (document.getElementById("login-form")) {

    window.showSignup = function () {
        document.getElementById("login-form").style.display = "none";
        document.getElementById("signup-form").style.display = "block";
    };

    window.showLogin = function () {
        document.getElementById("signup-form").style.display = "none";
        document.getElementById("login-form").style.display = "block";
    };

    window.login = function () {
        const username = document.getElementById("login-username").value;
        const password = document.getElementById("login-password").value;

        fetch(API_BASE + "login/", {
            method: "POST",
            headers: {
                "Content-Type": "application/json",
                "X-CSRFToken": getCookie("csrftoken")
            },
            body: JSON.stringify({ username, password }),
            credentials: "same-origin"
        })
        .then(r => r.json().then(data => ({ status: r.status, data })))
        .then(({ status, data }) => {
            if (status === 200 && data.success) {
                window.location.href = API_BASE + "dashboard/";
            } else {
                document.getElementById("login-error").innerText =
                    data.error || "Invalid username or password";
            }
        })
        .catch(() => {
            document.getElementById("login-error").innerText = "Network error";
        });
    };

    window.signup = function () {
        const username = document.getElementById("signup-username").value;
        const password = document.getElementById("signup-password").value;
        const language = document.getElementById("signup-language").value;

        fetch(API_BASE + "signup/", {
            method: "POST",
            headers: {
                "Content-Type": "application/json",
                "X-CSRFToken": getCookie("csrftoken")
            },
            body: JSON.stringify({ username, password, language }),
            credentials: "same-origin"
        })
        .then(r => r.json().then(data => ({ status: r.status, data })))
        .then(({ status, data }) => {
            if (status === 200 && data.success) {
                window.location.href = API_BASE + "dashboard/";
            } else {
                document.getElementById("signup-error").innerText =
                    data.error || "Signup failed";
            }
        })
        .catch(() => {
            document.getElementById("signup-error").innerText = "Network error";
        });
    };
}

// --- LOGOUT ---
window.logout = function () {
    fetch(API_BASE + "logout/", {
        method: "POST",
        headers: {
            "X-CSRFToken": getCookie("csrftoken")
        },
        credentials: "same-origin"
    })
    .then(() => {
        window.location.href = API_BASE;
    });
};

// --- DASHBOARD LOGIC ---
if (document.getElementById("profile-username")) {

    fetch(API_BASE + "profile/", { credentials: "same-origin" })
    .then(r => {
        if (r.status === 403) window.location.href = API_BASE;
        return r.json();
    })
    .then(profile => {
        document.getElementById("profile-username").innerText = profile.username;
        document.getElementById("profile-rank").innerText = profile.rank;
        document.getElementById("profile-language").innerText =
            profile.selected_language.charAt(0).toUpperCase() +
            profile.selected_language.slice(1);
        const select = document.getElementById("language-select");
        if (select) select.value = profile.selected_language;

        // header username (top-right)
        const headerName = document.getElementById('header-username');
        if (headerName) headerName.innerText = profile.username;
        const notif = document.getElementById('notif-count');
        if (notif) notif.innerText = profile.notifications_count || 0;

        // right-side XP card
        const xpCard = document.getElementById('xp-card-value');
        if (xpCard) xpCard.innerText = profile.xp || 0;
        const xpCardPct = document.getElementById('xp-card-percent');
        if (xpCardPct) xpCardPct.innerText = (profile.completion_percent || 0) + '%';

        // Profile page numeric summary & breakdown
        const numeric = document.getElementById('profile-completion-numeric');
        if (numeric) numeric.innerText = `${profile.completed_levels}/${profile.total_levels} — ${profile.completion_percent}%`;
        const completedSummary = document.getElementById('completed-summary');
        if (completedSummary) completedSummary.innerText = `${profile.completed_levels}/${profile.total_levels} (${profile.completion_percent}%)`;

        if (profile.by_difficulty) {
            const b = profile.by_difficulty.beginner || {completed:0, total:0};
            const m = profile.by_difficulty.moderate || {completed:0, total:0};
            const a = profile.by_difficulty.advanced || {completed:0, total:0};
            const bs = document.getElementById('beginner-stats'); if (bs) bs.innerText = `${b.completed}/${b.total}`;
            const ms = document.getElementById('moderate-stats'); if (ms) ms.innerText = `${m.completed}/${m.total}`;
            const as = document.getElementById('advanced-stats'); if (as) as.innerText = `${a.completed}/${a.total}`;
        }

        let xp = profile.xp;
        let next = 30, prev = 0;

        if (xp >= 100) { prev = 100; next = 100; }
        else if (xp >= 60) { prev = 60; next = 100; }
        else if (xp >= 30) { prev = 30; next = 60; }

        let percent = Math.min(100, ((xp - prev) / (next - prev)) * 100);

        document.getElementById("xp-bar").style.width = percent + "%";
        document.getElementById("xp-label").innerText = xp + " XP";
    });

    window.changeLanguage = function() {
        const sel = document.getElementById("language-select");
        if (!sel) return;
        const lang = sel.value;
        fetch(API_BASE + "levels/", {
            method: "POST",
            headers: {
                "Content-Type": "application/json",
                "X-CSRFToken": getCookie("csrftoken")
            },
            credentials: "same-origin",
            body: JSON.stringify({ language: lang })
        })
        .then(r => r.json())
        .then(res => {
            if (res.success) {
                location.reload();
            } else {
                alert(res.error || "Could not change language");
            }
        });
    };

    // Navigate to profile page
    window.goProfile = function() {
        window.location.href = API_BASE + "profile_page/";
    };

    // --- PC MODE / LIGHT THEME TOGGLE ---
    // PC mode is now enabled by default (body has classes set in templates). Remove stored UI toggles to avoid conflicts.
    try { localStorage.removeItem('uiMode'); } catch (e) { }

    // PROFILE PAGE: show XP, rank, completed levels
    if (document.getElementById("profile-page-username")) {
        fetch(API_BASE + "profile/", {credentials: "same-origin"})
        .then(r => {
            if (r.status === 403) window.location.href = API_BASE;
            return r.json();
        })
        .then(profile => {
            document.getElementById("profile-page-username").innerText = profile.username;
            document.getElementById("profile-page-rank").innerText = profile.rank;
            document.getElementById("profile-page-language").innerText = profile.selected_language.charAt(0).toUpperCase() + profile.selected_language.slice(1);
            let xp = profile.xp;
            let next = 30, prev = 0;
            if (xp >= 100) { prev = 100; next = 100; }
            else if (xp >= 60) { prev = 60; next = 100; }
            else if (xp >= 30) { prev = 30; next = 60; }
            let percent = Math.min(100, ((xp - prev) / (next - prev)) * 100);
            document.getElementById("profile-page-xp-bar").style.width = percent + "%";
            document.getElementById("profile-page-xp-label").innerText = xp + " XP";
        });

        fetch(API_BASE + "levels/", {credentials: "same-origin"})
        .then(r => r.json())
        .then(data => {
            const list = document.getElementById("completed-levels-list");
            const summary = document.getElementById("completed-summary");
            list.innerHTML = "";
            const completedLevels = data.levels.filter(l => l.completed);
            const totalLevels = data.levels.length;
            completedLevels.forEach(level => {
                const li = document.createElement("li");
                li.innerHTML = `
                    <span class="level-title">✅ ${level.title}</span>
                    <span class="level-meta"><span class="level-difficulty ${level.difficulty}-badge">${level.difficulty.charAt(0).toUpperCase() + level.difficulty.slice(1)}</span> <span class="level-xp">+${level.xp_reward} XP</span></span>
                `;
                li.onclick = () => { localStorage.setItem('currentLevel', level.number); window.location.href = API_BASE + 'level/'; };
                list.appendChild(li);
            });
            const percent = totalLevels ? (completedLevels.length / totalLevels) * 100 : 0;
            if (summary) summary.innerText = `${completedLevels.length}/${totalLevels} — ${Math.round(percent)}%`;
            if (!list.children.length) list.innerHTML = '<li>No completed levels yet — start a lesson!</li>';
        });
    }

    fetch(API_BASE + "levels/", { credentials: "same-origin" })
    .then(r => r.json())
    .then(data => {
        const beginner = document.getElementById("beginner-list");
        const moderate = document.getElementById("moderate-list");
        const advanced = document.getElementById("advanced-list");
        beginner.innerHTML = "";
        moderate.innerHTML = "";
        advanced.innerHTML = "";

        // Render levels and counts
        const total = data.levels.length;
        const completedCount = data.levels.filter(l => l.completed).length;
        data.levels.forEach(level => {
            const li = document.createElement("li");
            const title = `Level ${level.number}: ${level.title}`;
            const badgeClass = level.difficulty + '-badge';
            const difficultyLabel = level.difficulty.charAt(0).toUpperCase() + level.difficulty.slice(1);
            li.innerHTML = `
                <span class="level-title">${level.completed ? '✅ ' : ''}${title}</span>
                <span class="level-meta">
                    <span class="level-difficulty ${badgeClass}">${difficultyLabel}</span>
                    <span class="level-xp">+${level.xp_reward} XP</span>
                </span>
            `;
            if (level.completed) li.classList.add('completed');
            li.onclick = () => {
                localStorage.setItem("currentLevel", level.number);
                window.location.href = API_BASE + "level/";
            };
            if (level.difficulty === "beginner") beginner.appendChild(li);
            else if (level.difficulty === "moderate") moderate.appendChild(li);
            else advanced.appendChild(li);
        });
        // Update counts and summary
        const beginnerCount = data.levels.filter(l => l.difficulty === 'beginner').length || '';
        const moderateCount = data.levels.filter(l => l.difficulty === 'moderate').length || '';
        const advancedCount = data.levels.filter(l => l.difficulty === 'advanced').length || '';
        const levelsSummaryEl = document.getElementById('levels-summary');
        if (document.getElementById('beginner-count')) document.getElementById('beginner-count').innerText = beginnerCount;
        if (document.getElementById('moderate-count')) document.getElementById('moderate-count').innerText = moderateCount;
        if (document.getElementById('advanced-count')) document.getElementById('advanced-count').innerText = advancedCount;
        if (levelsSummaryEl) levelsSummaryEl.innerText = `${completedCount}/${total} completed`;
    });
}

// --- LEVEL PAGE LOGIC ---
if (document.getElementById("level-title")) {

    const levelNum = localStorage.getItem("currentLevel");

    if (!levelNum) {
        window.location.href = API_BASE + "dashboard/";
    }

    fetch(API_BASE + "level/" + levelNum + "/", { credentials: "same-origin" })
    .then(r => {
        if (r.status === 403) window.location.href = API_BASE;
        return r.json();
    })
    .then(level => {
        document.getElementById("level-title").innerText =
            `Level ${level.number}: ${level.title}`;
        document.getElementById("level-story").innerText = level.story;
        document.getElementById("level-syntax").innerText = level.syntax;
        document.getElementById("level-example").innerText = level.example;
        document.getElementById("level-quiz").innerText = level.quiz;
        document.getElementById("hint-text").innerText = level.hint;
    });

    window.showHint = function () {
        document.getElementById("hint-modal").style.display = "block";
    };

    window.closeHint = function () {
        document.getElementById("hint-modal").style.display = "none";
    };

    window.submitCode = function () {
        const code = document.getElementById("code-editor").value;

        fetch(API_BASE + "submit/", {
            method: "POST",
            headers: {
                "Content-Type": "application/json",
                "X-CSRFToken": getCookie("csrftoken")
            },
            body: JSON.stringify({ level: levelNum, code }),
            credentials: "same-origin"
        })
        .then(r => r.json())
        .then(res => {
            if (res.correct) {
                document.getElementById("submission-result").innerHTML =
                    `<span style="color:#7fd7ff;">Correct! +${res.xp_awarded} XP (${res.rank})</span>`;
            } else if (res.already_completed) {
                document.getElementById("submission-result").innerHTML =
                    `<span style="color:#7fd7ff;">Already completed!</span>`;
            } else {
                document.getElementById("submission-result").innerHTML =
                    `<span style="color:#ff6b6b;">Incorrect. Try again!</span>`;
            }
        });
    };
}
