const API_BASE = "/api/";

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
    window.showSignup = function() {
        document.getElementById("login-form").style.display = "none";
        document.getElementById("signup-form").style.display = "block";
    };
    window.showLogin = function() {
        document.getElementById("signup-form").style.display = "none";
        document.getElementById("login-form").style.display = "block";
    };
    window.login = function() {
        const username = document.getElementById("login-username").value;
        const password = document.getElementById("login-password").value;
        fetch(API_BASE + "login/", {
            method: "POST",
            headers: {"Content-Type": "application/json", "X-CSRFToken": getCookie("csrftoken")},
            body: JSON.stringify({username, password}),
        })
        .then(r => r.json().then(data => ({status: r.status, data})))
        .then(({status, data}) => {
            if (status === 200) {
                window.location = "dashboard.html";
            } else {
                document.getElementById("login-error").innerText = data.error || "Login failed";
            }
        });
    };
    window.signup = function() {
        const username = document.getElementById("signup-username").value;
        const password = document.getElementById("signup-password").value;
        const language = document.getElementById("signup-language").value;
        fetch(API_BASE + "signup/", {
            method: "POST",
            headers: {"Content-Type": "application/json", "X-CSRFToken": getCookie("csrftoken")},
            body: JSON.stringify({username, password, language}),
        })
        .then(r => r.json().then(data => ({status: r.status, data})))
        .then(({status, data}) => {
            if (status === 200) {
                window.location = "dashboard.html";
            } else {
                document.getElementById("signup-error").innerText = data.error || "Signup failed";
            }
        });
    };
}

// --- LOGOUT ---
window.logout = function() {
    fetch(API_BASE + "logout/", {method: "POST", headers: {"X-CSRFToken": getCookie("csrftoken")}})
    .then(() => window.location = "login.html");
};

// --- DASHBOARD LOGIC ---
if (document.getElementById("profile-username")) {
    fetch(API_BASE + "profile/")
    .then(r => {
        if (r.status === 403) window.location = "login.html";
        return r.json();
    })
    .then(profile => {
        document.getElementById("profile-username").innerText = profile.username;
        document.getElementById("profile-rank").innerText = profile.rank;
        document.getElementById("profile-language").innerText = profile.selected_language.charAt(0).toUpperCase() + profile.selected_language.slice(1);
        let xp = profile.xp;
        let next = 30, prev = 0;
        if (xp >= 100) { prev = 100; next = 100; }
        else if (xp >= 60) { prev = 60; next = 100; }
        else if (xp >= 30) { prev = 30; next = 60; }
        let percent = Math.min(100, ((xp - prev) / (next - prev)) * 100);
        document.getElementById("xp-bar").style.width = percent + "%";
        document.getElementById("xp-label").innerText = xp + " XP";
    });

    fetch(API_BASE + "levels/")
    .then(r => r.json())
    .then(data => {
        const list = document.getElementById("levels-list");
        list.innerHTML = "";
        data.levels.forEach(level => {
            const li = document.createElement("li");
            li.innerHTML = `<span>Level ${level.number}: ${level.title}</span><span class="level-xp">+${level.xp_reward} XP</span>`;
            li.onclick = () => {
                localStorage.setItem("currentLevel", level.number);
                window.location = "level.html";
            };
            list.appendChild(li);
        });
    });
}

// --- LEVEL PAGE LOGIC ---
if (document.getElementById("level-title")) {
    const levelNum = localStorage.getItem("currentLevel");
    fetch(API_BASE + "level/" + levelNum + "/")
    .then(r => {
        if (r.status === 403) window.location = "login.html";
        return r.json();
    })
    .then(level => {
        document.getElementById("level-title").innerText = `Level ${level.number}: ${level.title}`;
        document.getElementById("level-story").innerText = level.story;
        document.getElementById("level-syntax").innerText = level.syntax;
        document.getElementById("level-example").innerText = level.example;
        document.getElementById("level-quiz").innerText = level.quiz;
        document.getElementById("hint-text").innerText = level.hint;
    });

    window.showHint = function() {
        document.getElementById("hint-modal").style.display = "block";
    };
    window.closeHint = function() {
        document.getElementById("hint-modal").style.display = "none";
    };

    window.submitCode = function() {
        const code = document.getElementById("code-editor").value;
        fetch(API_BASE + "submit/", {
            method: "POST",
            headers: {"Content-Type": "application/json", "X-CSRFToken": getCookie("csrftoken")},
            body: JSON.stringify({level: levelNum, code}),
        })
        .then(r => r.json())
        .then(res => {
            if (res.correct) {
                document.getElementById("submission-result").innerHTML = `<span style="color:#7fd7ff;">Correct! +${res.xp} XP (${res.rank})</span>`;
            } else {
                document.getElementById("submission-result").innerHTML = `<span style="color:#ff6b6b;">Incorrect. Try again!</span>`;
            }
        });
    };
}