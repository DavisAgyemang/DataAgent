"use strict";
var __awaiter = (this && this.__awaiter) || function (thisArg, _arguments, P, generator) {
    function adopt(value) { return value instanceof P ? value : new P(function (resolve) { resolve(value); }); }
    return new (P || (P = Promise))(function (resolve, reject) {
        function fulfilled(value) { try { step(generator.next(value)); } catch (e) { reject(e); } }
        function rejected(value) { try { step(generator["throw"](value)); } catch (e) { reject(e); } }
        function step(result) { result.done ? resolve(result.value) : adopt(result.value).then(fulfilled, rejected); }
        step((generator = generator.apply(thisArg, _arguments || [])).next());
    });
};
class GovDataAgentClient {
    constructor() {
        this.conversationHistory = [];
        this.streamElement = document.getElementById("messageStream");
        this.inputElement = document.getElementById("userInput");
        this.sendButton = document.getElementById("sendBtn");
        // Setup a static unique user identity tracking parameter for the session
        this.userId = "user_" + Math.random().toString(36).substr(2, 9);
        this.init();
    }
    init() {
        // Event triggers
        this.sendButton.addEventListener("click", () => this.handleMessageSubmit());
        this.inputElement.addEventListener("keydown", (e) => {
            if (e.key === "Enter" && !e.shiftKey) {
                e.preventDefault();
                this.handleMessageSubmit();
            }
        });
    }
    handleMessageSubmit() {
        return __awaiter(this, void 0, void 0, function* () {
            const currentQuery = this.inputElement.value.trim();
            if (!currentQuery)
                return;
            // Clear input early for fluid UX
            this.inputElement.value = "";
            // 1. Render user message box to chat interface layout
            this.appendUserMessage(currentQuery);
            // 2. Prepare payload exactly matching DataAgentQuery
            const payload = {
                user: this.userId,
                query: currentQuery,
                history: [...this.conversationHistory] // Sends historical snapshots to backend context pipeline
            };
            // Update local history array for tracking subsequent turns
            this.conversationHistory.push({ role: "user", content: currentQuery });
            try {
                // Post payload pipeline metrics to your endpoint path layout
                const response = yield fetch('/v0.1.0/results', {
                    method: 'POST',
                    headers: { 'Content-Type': 'application/json' },
                    body: JSON.stringify(payload)
                });
                const data = yield response.json();
                if (data.status === "error" || !response.ok) {
                    throw new Error(data.message || "Server engine transmission error.");
                }
                // 3. Render Agent Data Cards matching expectations
                this.appendAgentResponse(data);
                // Update history array with the assistant's generated SQL query text
                this.conversationHistory.push({ role: "assistant", content: data.response });
            }
            catch (error) {
                this.appendErrorNotice(error.message || "An error occurred while retrieving backend data metrics.");
            }
        });
    }
    appendUserMessage(text) {
        const messageNode = document.createElement("div");
        messageNode.className = "message user-message";
        messageNode.innerHTML = `
            <div class="message-inner">
                <p>${this.escapeHtml(text)}</p>
            </div>
        `;
        this.streamElement.appendChild(messageNode);
        this.scrollToBottom();
    }
    appendAgentResponse(response) {
        const messageNode = document.createElement("div");
        messageNode.className = "message assistant-message";
        // Map column array elements cleanly into safe string fragments
        const headersHtml = response.columns.map(col => `<th>${this.escapeHtml(col)}</th>`).join("");
        // Loop records matrices to output rows matches safely
        const rowsHtml = response.data.map(row => {
            return `<tr>${response.columns.map(col => { var _a; return `<td>${this.escapeHtml(String((_a = row[col]) !== null && _a !== void 0 ? _a : ''))}</td>`; }).join("")}</tr>`;
        }).join("");
        messageNode.innerHTML = `
            <div class="avatar">🏛️</div>
            <div class="message-inner">
                <p class="response-text">Query successfully executed. Below you will see the result:</p>

                <div class="sql-block">
                    <div class="sql-header">
                        <span>Generated SQL Query</span>
                    </div>
                    <pre class="sql-code"><code>${this.escapeHtml(response.response)}</code></pre>
                </div>

                <div class="data-container">
                    <div class="data-header">Table</div>
                    <div class="table-wrapper">
                        <table class="result-table">
                            <thead><tr>${headersHtml}</tr></thead>
                            <tbody>${rowsHtml}</tbody>
                        </table>
                    </div>
                </div>
            </div>
        `;
        this.streamElement.appendChild(messageNode);
        this.scrollToBottom();
    }
    appendErrorNotice(errorMsg) {
        const errNode = document.createElement("div");
        errNode.className = "message assistant-message";
        errNode.innerHTML = `
            <div class="avatar">⚠️</div>
            <div class="message-inner">
                <p class="response-text" style="color: #d4351c; font-weight: bold;">Error: ${this.escapeHtml(errorMsg)}</p>
            </div>
        `;
        this.streamElement.appendChild(errNode);
        this.scrollToBottom();
    }
    scrollToBottom() {
        this.streamElement.scrollTop = this.streamElement.scrollHeight;
    }
    escapeHtml(unsafe) {
        return unsafe
            .replace(/&/g, "&amp;")
            .replace(/</g, "&lt;")
            .replace(/>/g, "&gt;")
            .replace(/"/g, "&quot;")
            .replace(/'/g, "&#039;");
    }
}
// Global invocation hook
window.addEventListener("DOMContentLoaded", () => new GovDataAgentClient());
