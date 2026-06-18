// 1. Structural Contracts matching your Pydantic Models exactly
interface ChatMessage {
    role: "user" | "assistant";
    content: string; // The raw question text OR the generated SQL query string
}

interface DataAgentQuery {
    user: string;
    query: string;
    history: ChatMessage[];
}

interface BackendResponse {
    statusCode?: number;
    status?: string;
    response: string; // This holds the generated SQL query
    data: Record<string, any>[]; // Array of row objects
    columns: string[]; // List of header column strings
    message?: string; // Appears only if an error occurs
}

class GovDataAgentClient {
    private userId: string;
    private conversationHistory: ChatMessage[] = [];

    // UI Elements
    private streamElement: HTMLElement;
    private inputElement: HTMLTextAreaElement;
    private sendButton: HTMLButtonElement;

    constructor() {
        this.streamElement = document.getElementById("messageStream") as HTMLElement;
        this.inputElement = document.getElementById("userInput") as HTMLTextAreaElement;
        this.sendButton = document.getElementById("sendBtn") as HTMLButtonElement;

        // Setup a static unique user identity tracking parameter for the session
        this.userId = "user_" + Math.random().toString(36).substr(2, 9);

        this.init();
    }

    private init(): void {
        // Event triggers
        this.sendButton.addEventListener("click", () => this.handleMessageSubmit());
        this.inputElement.addEventListener("keydown", (e: KeyboardEvent) => {
            if (e.key === "Enter" && !e.shiftKey) {
                e.preventDefault();
                this.handleMessageSubmit();
            }
        });
    }

    private async handleMessageSubmit(): Promise<void> {
        const currentQuery = this.inputElement.value.trim();
        if (!currentQuery) return;

        // Clear input early for fluid UX
        this.inputElement.value = "";

        // 1. Render user message box to chat interface layout
        this.appendUserMessage(currentQuery);

        // 2. Prepare payload exactly matching DataAgentQuery
        const payload: DataAgentQuery = {
            user: this.userId,
            query: currentQuery,
            history: [...this.conversationHistory] // Sends historical snapshots to backend context pipeline
        };

        // Update local history array for tracking subsequent turns
        this.conversationHistory.push({ role: "user", content: currentQuery });

        try {
            // Post payload pipeline metrics to your endpoint path layout
            const response = await fetch('/v0.1.0/results', {
                method: 'POST',
                headers: { 'Content-Type': 'application/json' },
                body: JSON.stringify(payload)
            });

            const data: BackendResponse = await response.json();

            if (data.status === "error" || !response.ok) {
                throw new Error(data.message || "Server engine transmission error.");
            }

            // 3. Render Agent Data Cards matching expectations
            this.appendAgentResponse(data);

            // Update history array with the assistant's generated SQL query text
            this.conversationHistory.push({ role: "assistant", content: data.response });

        } catch (error: any) {
            this.appendErrorNotice(error.message || "An error occurred while retrieving backend data metrics.");
        }
    }

    private appendUserMessage(text: string): void {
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

    private appendAgentResponse(response: BackendResponse): void {
        const messageNode = document.createElement("div");
        messageNode.className = "message assistant-message";

        // Map column array elements cleanly into safe string fragments
        const headersHtml = response.columns.map(col => `<th>${this.escapeHtml(col)}</th>`).join("");

        // Loop records matrices to output rows matches safely
        const rowsHtml = response.data.map(row => {
            return `<tr>${response.columns.map(col => `<td>${this.escapeHtml(String(row[col] ?? ''))}</td>`).join("")}</tr>`;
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

    private appendErrorNotice(errorMsg: string): void {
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

    private scrollToBottom(): void {
        this.streamElement.scrollTop = this.streamElement.scrollHeight;
    }

    private escapeHtml(unsafe: string): string {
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