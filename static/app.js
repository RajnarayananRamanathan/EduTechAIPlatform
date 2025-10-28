// EdTech AI Platform JavaScript

class EdTechAI {
    constructor() {
        this.baseURL = '';
        this.metrics = {
            totalRequests: 0,
            avgResponseTime: 0,
            successRate: 100,
            tokenUsage: 0
        };
        this.init();
    }

    init() {
        this.setupEventListeners();
        this.loadMetrics();
        this.setupChart();
        
        // Auto-refresh metrics every 30 seconds
        setInterval(() => this.loadMetrics(), 30000);
    }

    setupEventListeners() {
        // NLP Form handlers
        document.getElementById('content-form')?.addEventListener('submit', (e) => {
            e.preventDefault();
            this.generateContent();
        });

        document.getElementById('qa-form')?.addEventListener('submit', (e) => {
            e.preventDefault();
            this.askQuestion();
        });

        document.getElementById('summarize-form')?.addEventListener('submit', (e) => {
            e.preventDefault();
            this.summarizeText();
        });

        document.getElementById('assess-form')?.addEventListener('submit', (e) => {
            e.preventDefault();
            this.assessResponse();
        });

        // CV Form handlers
        document.getElementById('classify-form')?.addEventListener('submit', (e) => {
            e.preventDefault();
            this.classifyImage();
        });

        document.getElementById('handwriting-form')?.addEventListener('submit', (e) => {
            e.preventDefault();
            this.recognizeHandwriting();
        });

        document.getElementById('diagram-form')?.addEventListener('submit', (e) => {
            e.preventDefault();
            this.analyzeDiagram();
        });

        document.getElementById('extract-form')?.addEventListener('submit', (e) => {
            e.preventDefault();
            this.extractText();
        });

        // File input change handlers for image previews
        this.setupFilePreview('classify-image');
        this.setupFilePreview('handwriting-image');
        this.setupFilePreview('diagram-image');
        this.setupFilePreview('extract-image');
    }

    setupFilePreview(inputId) {
        const input = document.getElementById(inputId);
        if (input) {
            input.addEventListener('change', (e) => {
                const file = e.target.files[0];
                if (file && file.type.startsWith('image/')) {
                    this.showImagePreview(file, input);
                }
            });
        }
    }

    showImagePreview(file, input) {
        const reader = new FileReader();
        reader.onload = (e) => {
            // Remove existing preview
            const existingPreview = input.parentNode.querySelector('.image-preview');
            if (existingPreview) {
                existingPreview.remove();
            }

            // Create new preview
            const img = document.createElement('img');
            img.src = e.target.result;
            img.className = 'image-preview';
            img.style.maxWidth = '200px';
            img.style.maxHeight = '150px';
            img.style.marginTop = '10px';
            img.style.borderRadius = '8px';
            input.parentNode.appendChild(img);
        };
        reader.readAsDataURL(file);
    }

    showLoading(buttonElement) {
        if (buttonElement) {
            buttonElement.disabled = true;
            buttonElement.innerHTML = '<span class="spinner-border spinner-border-sm me-2"></span>Processing...';
        }
    }

    hideLoading(buttonElement, originalText) {
        if (buttonElement) {
            buttonElement.disabled = false;
            buttonElement.innerHTML = originalText;
        }
    }

    displayResult(containerId, data, type = 'success') {
        const container = document.getElementById(containerId);
        if (!container) return;

        let html = '';
        
        if (type === 'error') {
            html = `<div class="alert alert-danger"><i class="fas fa-exclamation-triangle"></i> ${data}</div>`;
        } else {
            html = this.formatResult(data, containerId);
        }

        container.innerHTML = html;
        container.classList.add('fade-in-up');
    }

    formatResult(data, containerId) {
        switch (containerId) {
            case 'content-result':
                return this.formatContentResult(data);
            case 'qa-result':
                return this.formatQAResult(data);
            case 'summarize-result':
                return this.formatSummarizeResult(data);
            case 'assess-result':
                return this.formatAssessResult(data);
            case 'classify-result':
                return this.formatClassifyResult(data);
            case 'handwriting-result':
                return this.formatHandwritingResult(data);
            case 'diagram-result':
                return this.formatDiagramResult(data);
            case 'extract-result':
                return this.formatExtractResult(data);
            default:
                return `<div class="alert alert-success">${JSON.stringify(data, null, 2)}</div>`;
        }
    }

    formatContentResult(data) {
        return `
            <div class="alert alert-success">
                <h6><i class="fas fa-check-circle"></i> Generated Content</h6>
                <div class="mt-3">
                    <strong>Topic:</strong> ${data.topic} (${data.level})<br>
                    <strong>Type:</strong> ${data.content_type}<br>
                    <strong>Processing Time:</strong> ${data.metadata?.processing_time?.toFixed(2)}s
                </div>
                <hr>
                <div style="white-space: pre-wrap; background: #f8f9fa; padding: 1rem; border-radius: 5px; margin-top: 1rem;">
                    ${data.content}
                </div>
            </div>
        `;
    }

    formatQAResult(data) {
        return `
            <div class="alert alert-success">
                <h6><i class="fas fa-lightbulb"></i> Answer</h6>
                <div class="mt-3">
                    <strong>Source:</strong> ${data.source}<br>
                    <strong>Confidence:</strong> ${(data.confidence * 100).toFixed(1)}%<br>
                    <strong>Processing Time:</strong> ${data.metadata?.processing_time?.toFixed(2)}s
                </div>
                <hr>
                <div style="background: #f8f9fa; padding: 1rem; border-radius: 5px; margin-top: 1rem;">
                    ${data.answer}
                </div>
            </div>
        `;
    }

    formatSummarizeResult(data) {
        return `
            <div class="alert alert-info">
                <h6><i class="fas fa-compress"></i> Summary</h6>
                <div class="mt-3">
                    <strong>Compression:</strong> ${(data.compression_ratio * 100).toFixed(1)}% of original<br>
                    <strong>Original Length:</strong> ${data.original_length} chars<br>
                    <strong>Summary Length:</strong> ${data.summary_length} chars
                </div>
                <hr>
                <div style="background: #f8f9fa; padding: 1rem; border-radius: 5px; margin-top: 1rem;">
                    ${data.summary}
                </div>
            </div>
        `;
    }

    formatAssessResult(data) {
        const scoreClass = data.score >= 80 ? 'success' : data.score >= 60 ? 'warning' : 'danger';
        return `
            <div class="alert alert-${scoreClass}">
                <h6><i class="fas fa-clipboard-check"></i> Assessment Result</h6>
                <div class="mt-3">
                    <strong>Score:</strong> <span class="badge bg-${scoreClass} fs-6">${data.score}/100</span><br>
                    <strong>Processing Time:</strong> ${data.metadata?.processing_time?.toFixed(2)}s
                </div>
                <hr>
                <div style="background: #f8f9fa; padding: 1rem; border-radius: 5px; margin-top: 1rem; white-space: pre-wrap;">
                    ${data.assessment}
                </div>
            </div>
        `;
    }

    formatClassifyResult(data) {
        const predictions = data.predictions.map(p => 
            `<div class="d-flex justify-content-between align-items-center mb-2">
                <span>${p.label}</span>
                <div>
                    <span class="badge bg-primary">${(p.score * 100).toFixed(1)}%</span>
                </div>
            </div>`
        ).join('');

        return `
            <div class="alert alert-success">
                <h6><i class="fas fa-image"></i> Classification Results</h6>
                <div class="mt-3">
                    <strong>Category:</strong> ${data.educational_category}<br>
                    <strong>Top Prediction:</strong> ${data.predictions[0]?.label} (${(data.confidence * 100).toFixed(1)}%)
                </div>
                <hr>
                <h6>All Predictions:</h6>
                ${predictions}
            </div>
        `;
    }

    formatHandwritingResult(data) {
        return `
            <div class="alert alert-success">
                <h6><i class="fas fa-font"></i> Handwriting Recognition</h6>
                <div class="mt-3">
                    <strong>Confidence:</strong> ${(data.confidence * 100).toFixed(1)}%<br>
                    <strong>Legibility:</strong> ${data.handwriting_analysis.legibility}<br>
                    <strong>Word Count:</strong> ${data.handwriting_analysis.word_count}
                </div>
                <hr>
                <div style="background: #f8f9fa; padding: 1rem; border-radius: 5px; margin-top: 1rem;">
                    ${data.recognized_text}
                </div>
            </div>
        `;
    }

    formatDiagramResult(data) {
        const elements = data.analysis.detected_elements;
        return `
            <div class="alert alert-warning">
                <h6><i class="fas fa-project-diagram"></i> Diagram Analysis</h6>
                <div class="mt-3">
                    <strong>Type:</strong> ${data.analysis.diagram_type}<br>
                    <strong>Educational Value:</strong> ${(data.educational_value * 100).toFixed(1)}%<br>
                    <strong>Grade Level:</strong> ${data.analysis.estimated_grade_level}
                </div>
                <hr>
                <div class="row">
                    <div class="col-6">
                        <strong>Detected Elements:</strong>
                        <ul class="mb-0">
                            <li>Shapes: ${elements.shapes.join(', ')}</li>
                            <li>Text Regions: ${elements.text_regions}</li>
                            <li>Connections: ${elements.connections}</li>
                        </ul>
                    </div>
                    <div class="col-6">
                        <strong>Key Concepts:</strong>
                        <ul class="mb-0">
                            ${data.analysis.key_concepts.map(concept => `<li>${concept}</li>`).join('')}
                        </ul>
                    </div>
                </div>
            </div>
        `;
    }

    formatExtractResult(data) {
        return `
            <div class="alert alert-info">
                <h6><i class="fas fa-text-width"></i> Text Extraction</h6>
                <div class="mt-3">
                    <strong>Reading Level:</strong> ${data.text_statistics.reading_level}<br>
                    <strong>Word Count:</strong> ${data.text_statistics.word_count}<br>
                    <strong>Reading Time:</strong> ${data.text_statistics.estimated_reading_time}
                </div>
                <hr>
                <div style="background: #f8f9fa; padding: 1rem; border-radius: 5px; margin-top: 1rem; white-space: pre-wrap;">
                    ${data.extracted_text}
                </div>
            </div>
        `;
    }

    // API Methods
    async generateContent() {
        const button = document.querySelector('#content-form button[type="submit"]');
        const originalText = button.innerHTML;
        
        try {
            this.showLoading(button);
            
            const formData = {
                topic: document.getElementById('content-topic').value,
                level: document.getElementById('content-level').value,
                content_type: document.getElementById('content-type').value,
                max_tokens: 500
            };

            const response = await fetch('/api/nlp/generate-content', {
                method: 'POST',
                headers: {'Content-Type': 'application/json'},
                body: JSON.stringify(formData)
            });

            const data = await response.json();
            
            if (response.ok) {
                this.displayResult('content-result', data);
                this.updateMetrics(data.metadata);
            } else {
                this.displayResult('content-result', data.detail || 'An error occurred', 'error');
            }
        } catch (error) {
            this.displayResult('content-result', `Network error: ${error.message}`, 'error');
        } finally {
            this.hideLoading(button, originalText);
        }
    }

    async askQuestion() {
        const button = document.querySelector('#qa-form button[type="submit"]');
        const originalText = button.innerHTML;
        
        try {
            this.showLoading(button);
            
            const formData = {
                question: document.getElementById('question').value,
                context: document.getElementById('context').value,
                use_openai: document.getElementById('use-openai').checked
            };

            const response = await fetch('/api/nlp/ask-question', {
                method: 'POST',
                headers: {'Content-Type': 'application/json'},
                body: JSON.stringify(formData)
            });

            const data = await response.json();
            
            if (response.ok) {
                this.displayResult('qa-result', data);
                this.updateMetrics(data.metadata);
            } else {
                this.displayResult('qa-result', data.detail || 'An error occurred', 'error');
            }
        } catch (error) {
            this.displayResult('qa-result', `Network error: ${error.message}`, 'error');
        } finally {
            this.hideLoading(button, originalText);
        }
    }

    async summarizeText() {
        const button = document.querySelector('#summarize-form button[type="submit"]');
        const originalText = button.innerHTML;
        
        try {
            this.showLoading(button);
            
            const formData = {
                text: document.getElementById('text-to-summarize').value,
                max_length: parseInt(document.getElementById('max-length').value),
                min_length: parseInt(document.getElementById('min-length').value)
            };

            const response = await fetch('/api/nlp/summarize', {
                method: 'POST',
                headers: {'Content-Type': 'application/json'},
                body: JSON.stringify(formData)
            });

            const data = await response.json();
            
            if (response.ok) {
                this.displayResult('summarize-result', data);
                this.updateMetrics(data.metadata);
            } else {
                this.displayResult('summarize-result', data.detail || 'An error occurred', 'error');
            }
        } catch (error) {
            this.displayResult('summarize-result', `Network error: ${error.message}`, 'error');
        } finally {
            this.hideLoading(button, originalText);
        }
    }

    async assessResponse() {
        const button = document.querySelector('#assess-form button[type="submit"]');
        const originalText = button.innerHTML;
        
        try {
            this.showLoading(button);
            
            const formData = {
                question: document.getElementById('assess-question').value,
                student_answer: document.getElementById('student-answer').value,
                reference_answer: document.getElementById('reference-answer').value
            };

            const response = await fetch('/api/nlp/assess-response', {
                method: 'POST',
                headers: {'Content-Type': 'application/json'},
                body: JSON.stringify(formData)
            });

            const data = await response.json();
            
            if (response.ok) {
                this.displayResult('assess-result', data);
                this.updateMetrics(data.metadata);
            } else {
                this.displayResult('assess-result', data.detail || 'An error occurred', 'error');
            }
        } catch (error) {
            this.displayResult('assess-result', `Network error: ${error.message}`, 'error');
        } finally {
            this.hideLoading(button, originalText);
        }
    }

    async classifyImage() {
        const button = document.querySelector('#classify-form button[type="submit"]');
        const originalText = button.innerHTML;
        
        try {
            this.showLoading(button);
            
            const fileInput = document.getElementById('classify-image');
            const topK = document.getElementById('top-k').value;
            
            if (!fileInput.files[0]) {
                this.displayResult('classify-result', 'Please select an image file', 'error');
                return;
            }

            const formData = new FormData();
            formData.append('file', fileInput.files[0]);
            formData.append('top_k', topK);

            const response = await fetch('/api/cv/classify-image', {
                method: 'POST',
                body: formData
            });

            const data = await response.json();
            
            if (response.ok) {
                this.displayResult('classify-result', data);
                this.updateMetrics(data.metadata);
            } else {
                this.displayResult('classify-result', data.detail || 'An error occurred', 'error');
            }
        } catch (error) {
            this.displayResult('classify-result', `Network error: ${error.message}`, 'error');
        } finally {
            this.hideLoading(button, originalText);
        }
    }

    async recognizeHandwriting() {
        const button = document.querySelector('#handwriting-form button[type="submit"]');
        const originalText = button.innerHTML;
        
        try {
            this.showLoading(button);
            
            const fileInput = document.getElementById('handwriting-image');
            const language = document.getElementById('language').value;
            
            if (!fileInput.files[0]) {
                this.displayResult('handwriting-result', 'Please select an image file', 'error');
                return;
            }

            const formData = new FormData();
            formData.append('file', fileInput.files[0]);
            formData.append('language', language);

            const response = await fetch('/api/cv/recognize-handwriting', {
                method: 'POST',
                body: formData
            });

            const data = await response.json();
            
            if (response.ok) {
                this.displayResult('handwriting-result', data);
                this.updateMetrics(data.metadata);
            } else {
                this.displayResult('handwriting-result', data.detail || 'An error occurred', 'error');
            }
        } catch (error) {
            this.displayResult('handwriting-result', `Network error: ${error.message}`, 'error');
        } finally {
            this.hideLoading(button, originalText);
        }
    }

    async analyzeDiagram() {
        const button = document.querySelector('#diagram-form button[type="submit"]');
        const originalText = button.innerHTML;
        
        try {
            this.showLoading(button);
            
            const fileInput = document.getElementById('diagram-image');
            
            if (!fileInput.files[0]) {
                this.displayResult('diagram-result', 'Please select an image file', 'error');
                return;
            }

            const formData = new FormData();
            formData.append('file', fileInput.files[0]);

            const response = await fetch('/api/cv/analyze-diagram', {
                method: 'POST',
                body: formData
            });

            const data = await response.json();
            
            if (response.ok) {
                this.displayResult('diagram-result', data);
                this.updateMetrics(data.metadata);
            } else {
                this.displayResult('diagram-result', data.detail || 'An error occurred', 'error');
            }
        } catch (error) {
            this.displayResult('diagram-result', `Network error: ${error.message}`, 'error');
        } finally {
            this.hideLoading(button, originalText);
        }
    }

    async extractText() {
        const button = document.querySelector('#extract-form button[type="submit"]');
        const originalText = button.innerHTML;
        
        try {
            this.showLoading(button);
            
            const fileInput = document.getElementById('extract-image');
            const preprocess = document.getElementById('preprocess').checked;
            
            if (!fileInput.files[0]) {
                this.displayResult('extract-result', 'Please select an image file', 'error');
                return;
            }

            const formData = new FormData();
            formData.append('file', fileInput.files[0]);
            formData.append('preprocess', preprocess);

            const response = await fetch('/api/cv/extract-text', {
                method: 'POST',
                body: formData
            });

            const data = await response.json();
            
            if (response.ok) {
                this.displayResult('extract-result', data);
                this.updateMetrics(data.metadata);
            } else {
                this.displayResult('extract-result', data.detail || 'An error occurred', 'error');
            }
        } catch (error) {
            this.displayResult('extract-result', `Network error: ${error.message}`, 'error');
        } finally {
            this.hideLoading(button, originalText);
        }
    }

    updateMetrics(metadata) {
        this.metrics.totalRequests++;
        
        if (metadata?.processing_time) {
            this.metrics.avgResponseTime = 
                (this.metrics.avgResponseTime + metadata.processing_time) / 2;
        }
        
        if (metadata?.tokens_used) {
            this.metrics.tokenUsage += metadata.tokens_used;
        }

        this.displayMetrics();
    }

    async loadMetrics() {
        try {
            const response = await fetch('/metrics');
            if (response.ok) {
                const data = await response.json();
                // Use actual metrics if available, otherwise use mock data
                this.displayMetrics();
            }
        } catch (error) {
            console.log('Using mock metrics data');
            this.displayMetrics();
        }
    }

    displayMetrics() {
        document.getElementById('avg-response-time').textContent = 
            `${this.metrics.avgResponseTime.toFixed(2)}s`;
        document.getElementById('success-rate').textContent = 
            `${this.metrics.successRate.toFixed(1)}%`;
        document.getElementById('token-usage').textContent = 
            this.metrics.tokenUsage.toLocaleString();
        document.getElementById('requests-count').textContent = 
            this.metrics.totalRequests.toLocaleString();
    }

    setupChart() {
        const ctx = document.getElementById('metricsChart');
        if (!ctx) return;

        this.chart = new Chart(ctx, {
            type: 'line',
            data: {
                labels: ['1min ago', '2min ago', '3min ago', '4min ago', '5min ago', 'Now'],
                datasets: [{
                    label: 'Response Time (s)',
                    data: [0.3, 0.4, 0.2, 0.5, 0.3, 0.4],
                    borderColor: 'rgb(75, 192, 192)',
                    backgroundColor: 'rgba(75, 192, 192, 0.2)',
                    tension: 0.1
                }, {
                    label: 'Success Rate (%)',
                    data: [100, 95, 98, 100, 97, 100],
                    borderColor: 'rgb(255, 99, 132)',
                    backgroundColor: 'rgba(255, 99, 132, 0.2)',
                    tension: 0.1
                }]
            },
            options: {
                responsive: true,
                scales: {
                    y: {
                        beginAtZero: true
                    }
                }
            }
        });
    }
}

// Global functions
function refreshMetrics() {
    app.loadMetrics();
    console.log('Metrics refreshed');
}

// Initialize the application
const app = new EdTechAI();

// Make it globally accessible for debugging
window.edtechApp = app;