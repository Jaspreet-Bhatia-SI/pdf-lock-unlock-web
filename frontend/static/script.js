let currentMode = 'lock';

function switchTab(mode) {
    currentMode = mode;
    const lockTab = document.getElementById('tab-lock');
    const unlockTab = document.getElementById('tab-unlock');
    const btnText = document.getElementById('btnText');
    const statusMsg = document.getElementById('statusMsg');
    
    // Clear status
    statusMsg.classList.add('hidden');
    
    if (mode === 'lock') {
        // Active styling for Lock
        lockTab.className = "flex-1 py-3 px-4 rounded-lg text-sm font-semibold transition-all duration-300 bg-blue-600 shadow-lg text-white";
        // Inactive styling for Unlock
        unlockTab.className = "flex-1 py-3 px-4 rounded-lg text-sm font-semibold transition-all duration-300 text-gray-400 hover:text-white hover:bg-gray-700/50";
        btnText.textContent = "Lock Document";
    } else {
        // Active styling for Unlock
        unlockTab.className = "flex-1 py-3 px-4 rounded-lg text-sm font-semibold transition-all duration-300 bg-purple-600 shadow-lg text-white";
        // Inactive styling for Lock
        lockTab.className = "flex-1 py-3 px-4 rounded-lg text-sm font-semibold transition-all duration-300 text-gray-400 hover:text-white hover:bg-gray-700/50";
        btnText.textContent = "Unlock Document";
    }
}

function handleDrop(event) {
    event.preventDefault();
    const fileInput = document.getElementById('fileInput');
    if (event.dataTransfer.files && event.dataTransfer.files.length > 0) {
        fileInput.files = event.dataTransfer.files;
        updateFileName();
    }
}

function updateFileName() {
    const fileInput = document.getElementById('fileInput');
    const fileDisplay = document.getElementById('fileDisplay');
    
    if (fileInput.files && fileInput.files.length > 0) {
        const fileName = fileInput.files[0].name;
        fileDisplay.innerHTML = `
            <svg class="w-12 h-12 mx-auto text-green-400 mb-2" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="1.5" d="M9 12l2 2 4-4m6 2a9 9 0 11-18 0 9 9 0 0118 0z"></path></svg>
            <p class="text-white font-medium truncate px-4">${fileName}</p>
            <p class="text-xs text-blue-400 hover:text-blue-300 mt-1">Click to change file</p>
        `;
    }
}

document.getElementById('pdfForm').addEventListener('submit', async (e) => {
    e.preventDefault();
    
    const fileInput = document.getElementById('fileInput');
    const passwordInput = document.getElementById('passwordInput');
    const statusMsg = document.getElementById('statusMsg');
    const submitBtn = document.getElementById('submitBtn');
    const spinner = document.getElementById('spinner');
    const btnText = document.getElementById('btnText');
    
    // Validation
    if (!fileInput.files || fileInput.files.length === 0) {
        showStatus("Please select a PDF file first.", "text-red-400");
        return;
    }
    if (!passwordInput.value) {
        showStatus("Please enter a password.", "text-red-400");
        return;
    }

    const file = fileInput.files[0];
    const formData = new FormData();
    formData.append('file', file);
    formData.append('password', passwordInput.value);

    // UI Loading state
    submitBtn.disabled = true;
    submitBtn.classList.add('opacity-75', 'cursor-not-allowed');
    spinner.classList.remove('hidden');
    const originalText = btnText.textContent;
    btnText.textContent = "Processing...";
    statusMsg.classList.add('hidden');

    try {
        const endpoint = currentMode === 'lock' ? '/api/lock' : '/api/unlock';
        const response = await fetch(endpoint, {
            method: 'POST',
            body: formData
        });

        if (response.ok) {
            // Success - trigger download
            const blob = await response.blob();
            const url = window.URL.createObjectURL(blob);
            const a = document.createElement('a');
            a.style.display = 'none';
            a.href = url;
            
            // Get filename from response header if available
            const contentDisposition = response.headers.get('content-disposition');
            let filename = currentMode === 'lock' ? `locked_${file.name}` : `unlocked_${file.name}`;
            if (contentDisposition && contentDisposition.indexOf('filename=') !== -1) {
                const matches = /filename[^;=\n]*=((['"]).*?\2|[^;\n]*)/.exec(contentDisposition);
                if (matches != null && matches[1]) {
                    filename = matches[1].replace(/['"]/g, '');
                }
            }
            
            a.download = filename;
            document.body.appendChild(a);
            a.click();
            window.URL.revokeObjectURL(url);
            
            showStatus("Success! File downloading...", "text-green-400");
            
            // Reset form
            setTimeout(() => {
                fileInput.value = '';
                passwordInput.value = '';
                document.getElementById('fileDisplay').innerHTML = `
                    <svg class="w-12 h-12 mx-auto text-gray-400" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="1.5" d="M7 16a4 4 0 01-.88-7.903A5 5 0 1115.9 6L16 6a5 5 0 011 9.9M15 13l-3-3m0 0l-3 3m3-3v12"></path></svg>
                    <p class="text-gray-300 font-medium">Click to upload or drag and drop</p>
                    <p class="text-xs text-gray-500">PDF files only</p>
                `;
            }, 2000);
            
        } else {
            // Error
            const errorData = await response.json();
            showStatus(errorData.error || "An error occurred.", "text-red-400");
        }
    } catch (error) {
        showStatus("Network error occurred.", "text-red-400");
    } finally {
        // UI Reset state
        submitBtn.disabled = false;
        submitBtn.classList.remove('opacity-75', 'cursor-not-allowed');
        spinner.classList.add('hidden');
        btnText.textContent = originalText;
    }
});

function showStatus(message, colorClass) {
    const statusMsg = document.getElementById('statusMsg');
    statusMsg.textContent = message;
    statusMsg.className = `text-center text-sm font-medium mt-4 ${colorClass}`;
    statusMsg.classList.remove('hidden');
}
