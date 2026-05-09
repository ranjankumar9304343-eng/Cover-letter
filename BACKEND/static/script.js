const form = document.getElementById("resumeForm");

form.addEventListener("submit", async function(e) {
    e.preventDefault();

    const formData = new FormData(form);

    const jsonData = {
        name: formData.get("name"),
        email: formData.get("email"),
        contact: formData.get("contact"),
        skills: formData.get("skills"),
        linkedin: formData.get("linkedin"),
        github: formData.get("github"),
        experience: formData.get("experience"),
        role: formData.get("role")
    };

    try {

        alert("⏳ Generating Resume...");

        const response = await fetch("http://127.0.0.1:5000/generate", {
            method: "POST",
            headers: {
                "Content-Type": "application/json"
            },
            body: JSON.stringify(jsonData)
        });

        if (!response.ok) {
            throw new Error("Server error");
        }

        const blob = await response.blob();

        const url = window.URL.createObjectURL(blob);
        const a = document.createElement("a");
        a.href = url;
        a.download = "Resume.zip";
        document.body.appendChild(a);
        a.click();
        a.remove();

        window.URL.revokeObjectURL(url);

        alert("✅ Resume Generated Successfully!");

    } catch (error) {
        console.error(error);
        alert("❌ Error generating resume");
    }
});