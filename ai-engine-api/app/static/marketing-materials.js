// app/static/marketing-materials.js

// Example function to render the Marketing Materials step
function renderMaterialsStep(inputSection, outputSection) {
    // Render Design Graphics Section
    renderDesignGraphics(inputSection);

    // Render Compose Email Section
    renderComposeEmail(inputSection);

    // Action Button for Materials Step
    const generateMaterialsBtn = document.createElement("button");
    generateMaterialsBtn.id = "generate-materials-btn";
    generateMaterialsBtn.innerText = "Generate Marketing Materials";
    generateMaterialsBtn.style.padding = "10px 20px";
    generateMaterialsBtn.style.backgroundColor = "#d42322";
    generateMaterialsBtn.style.color = "white";
    generateMaterialsBtn.style.border = "none";
    generateMaterialsBtn.style.borderRadius = "5px";
    generateMaterialsBtn.style.cursor = "pointer";
    generateMaterialsBtn.style.marginTop = "10px";
    generateMaterialsBtn.style.fontSize = "14px";
    inputSection.appendChild(generateMaterialsBtn);

    // Event Listener for Generate Materials Button
    generateMaterialsBtn.addEventListener("click", () => {
        // Collect necessary data from Design Graphics and Compose Email sections
        // For example, selected images and email content

        // Placeholder for actual implementation
        alert("Marketing materials generated successfully!");
    });
}

// Example renderComposeEmail function with debugging logs
function renderComposeEmail(inputSection) {
    const section = document.createElement("div");
    section.classList.add("compose-email-section");

    const title = document.createElement("h3");
    title.innerText = "Compose Email";
    section.appendChild(title);

    // Quill Editor Container
    const editorContainer = document.createElement("div");
    editorContainer.id = "quill-editor"; // Ensure this ID matches the selector
    editorContainer.classList.add("quill-editor");
    section.appendChild(editorContainer);

    // Hidden HTML Editor
    const htmlEditorContainer = document.createElement("div");
    htmlEditorContainer.id = "html-editor-container";
    htmlEditorContainer.style.display = "none";
    htmlEditorContainer.style.marginTop = "15px";

    const htmlLabel = document.createElement("label");
    htmlLabel.innerText = "HTML Editor:";
    htmlEditorContainer.appendChild(htmlLabel);

    const htmlTextarea = document.createElement("textarea");
    htmlTextarea.id = "html-editor";
    htmlTextarea.style.width = "100%";
    htmlTextarea.style.height = "150px";
    htmlEditorContainer.appendChild(htmlTextarea);

    section.appendChild(htmlEditorContainer);

    // Toggle Button for HTML Editor
    const toggleHtmlBtn = document.createElement("button");
    toggleHtmlBtn.id = "toggle-html-editor-btn";
    toggleHtmlBtn.innerText = "Edit HTML";
    toggleHtmlBtn.style.padding = "8px 16px";
    toggleHtmlBtn.style.backgroundColor = "#d42322";
    toggleHtmlBtn.style.color = "white";
    toggleHtmlBtn.style.border = "none";
    toggleHtmlBtn.style.borderRadius = "5px";
    toggleHtmlBtn.style.cursor = "pointer";
    toggleHtmlBtn.style.marginTop = "10px";
    toggleHtmlBtn.style.fontSize = "14px";
    section.appendChild(toggleHtmlBtn);

    // Preview Button
    const previewBtn = document.createElement("button");
    previewBtn.id = "preview-email-btn";
    previewBtn.innerText = "Preview Email";
    previewBtn.style.padding = "8px 16px";
    previewBtn.style.backgroundColor = "#28a745";
    previewBtn.style.color = "white";
    previewBtn.style.border = "none";
    previewBtn.style.borderRadius = "5px";
    previewBtn.style.cursor = "pointer";
    previewBtn.style.marginTop = "10px";
    previewBtn.style.marginLeft = "10px";
    previewBtn.style.fontSize = "14px";
    section.appendChild(previewBtn);

    // Email Preview Container
    const previewContainer = document.createElement("div");
    previewContainer.classList.add("email-preview");
    previewContainer.id = "email-preview";
    section.appendChild(previewContainer);

    // Action Button
    const submitEmailBtn = document.createElement("button");
    submitEmailBtn.id = "submit-email-btn";
    submitEmailBtn.innerText = "Submit Email";
    submitEmailBtn.style.padding = "10px 20px";
    submitEmailBtn.style.backgroundColor = "#d42322";
    submitEmailBtn.style.color = "white";
    submitEmailBtn.style.border = "none";
    submitEmailBtn.style.borderRadius = "5px";
    submitEmailBtn.style.cursor = "pointer";
    submitEmailBtn.style.marginTop = "10px";
    submitEmailBtn.style.fontSize = "14px";
    section.appendChild(submitEmailBtn);

    inputSection.appendChild(section);

    // Verify that the #quill-editor exists
    const quillEditor = document.getElementById("quill-editor");
    if (!quillEditor) {
        console.error("Quill editor container (#quill-editor) not found.");
        return;
    } else {
        console.log("Quill editor container found.");
    }

    // Initialize Quill Editor
    let quill;
    try {
        quill = new Quill('#quill-editor', {
            theme: 'snow',
            modules: {
                toolbar: [
                    [{ 'header': [1, 2, 3, false] }],
                    ['bold', 'italic', 'underline'],
                    ['image', 'code-block'],
                    [{ 'list': 'ordered'}, { 'list': 'bullet' }],
                    ['link', 'clean']
                ]
            }
        });
        console.log("Quill initialized successfully.");
    } catch (error) {
        console.error("Error initializing Quill:", error);
    }

    // Toggle HTML Editor
    toggleHtmlBtn.addEventListener("click", () => {
        if (!quill) {
            console.error("Quill instance is not initialized.");
            return;
        }

        const htmlEditor = document.getElementById("html-editor-container");
        if (htmlEditor.style.display === "none") {
            // Populate HTML textarea with Quill content
            htmlTextarea.value = quill.root.innerHTML;
            htmlEditor.style.display = "block";
            toggleHtmlBtn.innerText = "Edit Rich Text";
        } else {
            // Update Quill content with HTML textarea
            quill.root.innerHTML = htmlTextarea.value;
            htmlEditor.style.display = "none";
            toggleHtmlBtn.innerText = "Edit HTML";
        }
    });

    // Preview Email
    previewBtn.addEventListener("click", () => {
        if (!quill) {
            console.error("Quill instance is not initialized.");
            return;
        }

        const preview = document.getElementById("email-preview");
        preview.innerHTML = quill.root.innerHTML;
    });

    // Submit Email
    submitEmailBtn.addEventListener("click", () => {
        if (!quill) {
            console.error("Quill instance is not initialized.");
            return;
        }

        const emailContent = quill.root.innerHTML;
        // Validate email content if needed

        // Simulate API call to submit email content
        fetch('/api/compose-email', {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json'
            },
            body: JSON.stringify({ emailContent })
        })
        .then(response => response.json())
        .then(data => {
            alert("Email composed successfully!");
            // Optionally, add to updates panel
            addUpdate("Email composed and submitted.");
        })
        .catch(error => {
            console.error('Error composing email:', error);
            alert('Failed to compose email. Please try again.');
        });
    });

    // Enable Drag and Drop within Quill Editor
    enableDragAndDrop(quill);
}
