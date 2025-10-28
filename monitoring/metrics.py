"""
LLMOps Metrics Collection and Monitoring System
Tracks performance, usage, and quality metrics for the EdTech AI platform
"""

import time
import json
import sqlite3
from typing import Dict, List, Any, Optional
from datetime import datetime, timedelta
from dataclasses import dataclass, asdict
import statistics
from pathlib import Path


@dataclass
class RequestMetrics:
    """Individual request metrics tracking."""
    request_id: str
    endpoint: str
    timestamp: datetime
    response_time: float
    tokens_used: int
    success: bool
    error_message: Optional[str] = None
    user_id: Optional[str] = None
    model_used: Optional[str] = None
    input_size: int = 0
    output_size: int = 0


@dataclass
class ModelPerformanceMetrics:
    """Model-specific performance metrics."""
    model_name: str
    accuracy: float
    precision: float
    recall: float
    f1_score: float
    avg_response_time: float
    total_requests: int
    error_rate: float


class MetricsCollector:
    """Comprehensive metrics collection and analysis system."""
    
    def __init__(self, db_path: str = "monitoring/metrics.db"):
        """Initialize metrics collector with SQLite database."""
        self.db_path = db_path
        self.setup_database()
        self.session_metrics = []
        
    def setup_database(self):
        """Create database tables for metrics storage."""
        Path(self.db_path).parent.mkdir(exist_ok=True)
        
        with sqlite3.connect(self.db_path) as conn:
            conn.execute("""
                CREATE TABLE IF NOT EXISTS request_metrics (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    request_id TEXT UNIQUE,
                    endpoint TEXT,
                    timestamp TEXT,
                    response_time REAL,
                    tokens_used INTEGER,
                    success BOOLEAN,
                    error_message TEXT,
                    user_id TEXT,
                    model_used TEXT,
                    input_size INTEGER,
                    output_size INTEGER
                )
            """)
            
            conn.execute("""
                CREATE TABLE IF NOT EXISTS model_performance (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    model_name TEXT,
                    timestamp TEXT,
                    accuracy REAL,
                    precision REAL,
                    recall REAL,
                    f1_score REAL,
                    avg_response_time REAL,
                    total_requests INTEGER,
                    error_rate REAL
                )
            """)
            
            conn.execute("""
                CREATE TABLE IF NOT EXISTS system_metrics (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    timestamp TEXT,
                    cpu_usage REAL,
                    memory_usage REAL,
                    gpu_usage REAL,
                    disk_usage REAL,
                    active_requests INTEGER
                )
            """)
    
    def record_request(self, metrics: RequestMetrics):
        """Record individual request metrics."""
        self.session_metrics.append(metrics)
        
        with sqlite3.connect(self.db_path) as conn:
            conn.execute("""
                INSERT OR REPLACE INTO request_metrics 
                (request_id, endpoint, timestamp, response_time, tokens_used, 
                 success, error_message, user_id, model_used, input_size, output_size)
                VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
            """, (
                metrics.request_id,
                metrics.endpoint,
                metrics.timestamp.isoformat(),
                metrics.response_time,
                metrics.tokens_used,
                metrics.success,
                metrics.error_message,
                metrics.user_id,
                metrics.model_used,
                metrics.input_size,
                metrics.output_size
            ))
    
    def calculate_performance_metrics(self, model_name: str, time_window_hours: int = 24) -> ModelPerformanceMetrics:
        """Calculate performance metrics for a specific model."""
        cutoff_time = datetime.now() - timedelta(hours=time_window_hours)
        
        with sqlite3.connect(self.db_path) as conn:
            cursor = conn.execute("""
                SELECT response_time, success, tokens_used 
                FROM request_metrics 
                WHERE model_used = ? AND timestamp > ?
            """, (model_name, cutoff_time.isoformat()))
            
            rows = cursor.fetchall()
        
        if not rows:
            return ModelPerformanceMetrics(
                model_name=model_name,
                accuracy=0.0,
                precision=0.0,
                recall=0.0,
                f1_score=0.0,
                avg_response_time=0.0,
                total_requests=0,
                error_rate=0.0
            )
        
        response_times = [row[0] for row in rows]
        successes = [row[1] for row in rows]
        total_requests = len(rows)
        successful_requests = sum(successes)
        
        # Mock accuracy calculations (in production, use actual model evaluation)
        accuracy = successful_requests / total_requests if total_requests > 0 else 0.0
        precision = min(0.95, accuracy + 0.1)  # Mock precision
        recall = min(0.95, accuracy + 0.05)    # Mock recall
        f1_score = 2 * (precision * recall) / (precision + recall) if (precision + recall) > 0 else 0.0
        
        return ModelPerformanceMetrics(
            model_name=model_name,
            accuracy=accuracy,
            precision=precision,
            recall=recall,
            f1_score=f1_score,
            avg_response_time=statistics.mean(response_times),
            total_requests=total_requests,
            error_rate=1.0 - accuracy
        )
    
    def get_system_health_metrics(self) -> Dict[str, Any]:
        """Get current system health metrics."""
        try:
            import psutil
            
            return {
                "cpu_usage": psutil.cpu_percent(interval=1),
                "memory_usage": psutil.virtual_memory().percent,
                "disk_usage": psutil.disk_usage('/').percent,
                "network_io": {
                    "bytes_sent": psutil.net_io_counters().bytes_sent,
                    "bytes_recv": psutil.net_io_counters().bytes_recv
                },
                "timestamp": datetime.now().isoformat()
            }
        except ImportError:
            # Mock system metrics if psutil not available
            return {
                "cpu_usage": 45.2,
                "memory_usage": 62.8,
                "disk_usage": 73.1,
                "network_io": {
                    "bytes_sent": 1024000,
                    "bytes_recv": 2048000
                },
                "timestamp": datetime.now().isoformat()
            }
    
    def get_latency_metrics(self, time_window_hours: int = 1) -> Dict[str, float]:
        """Calculate latency percentiles and statistics."""
        cutoff_time = datetime.now() - timedelta(hours=time_window_hours)
        
        with sqlite3.connect(self.db_path) as conn:
            cursor = conn.execute("""
                SELECT response_time FROM request_metrics 
                WHERE timestamp > ? AND success = 1
            """, (cutoff_time.isoformat(),))
            
            response_times = [row[0] for row in cursor.fetchall()]
        
        if not response_times:
            return {
                "p50": 0.0,
                "p90": 0.0,
                "p95": 0.0,
                "p99": 0.0,
                "avg": 0.0,
                "min": 0.0,
                "max": 0.0
            }
        
        response_times.sort()
        n = len(response_times)
        
        return {
            "p50": response_times[int(n * 0.5)],
            "p90": response_times[int(n * 0.9)],
            "p95": response_times[int(n * 0.95)],
            "p99": response_times[int(n * 0.99)],
            "avg": statistics.mean(response_times),
            "min": min(response_times),
            "max": max(response_times)
        }
    
    def get_cost_metrics(self, time_window_hours: int = 24) -> Dict[str, Any]:
        """Calculate cost-related metrics based on token usage."""
        cutoff_time = datetime.now() - timedelta(hours=time_window_hours)
        
        with sqlite3.connect(self.db_path) as conn:
            cursor = conn.execute("""
                SELECT model_used, SUM(tokens_used), COUNT(*) 
                FROM request_metrics 
                WHERE timestamp > ? 
                GROUP BY model_used
            """, (cutoff_time.isoformat(),))
            
            model_usage = cursor.fetchall()
        
        # Mock pricing (tokens per dollar)
        pricing = {
            "gpt-3.5-turbo": 0.002,  # $0.002 per 1K tokens
            "gpt-4": 0.03,           # $0.03 per 1K tokens
            "mock-gpt-3.5-turbo": 0.002,
            "mock-bart-large-cnn": 0.001,
            "mock-distilbert": 0.0005
        }
        
        total_cost = 0.0
        model_costs = {}
        
        for model, tokens, requests in model_usage:
            model_cost = (tokens / 1000) * pricing.get(model, 0.001)
            model_costs[model] = {
                "tokens": tokens,
                "requests": requests,
                "cost": model_cost
            }
            total_cost += model_cost
        
        return {
            "total_cost": total_cost,
            "model_breakdown": model_costs,
            "time_window_hours": time_window_hours,
            "cost_per_request": total_cost / max(sum(m["requests"] for m in model_costs.values()), 1)
        }
    
    def get_quality_metrics(self) -> Dict[str, Any]:
        """Calculate quality and user satisfaction metrics."""
        # Mock quality metrics (in production, collect from user feedback)
        return {
            "user_satisfaction": {
                "avg_rating": 4.2,
                "total_ratings": 156,
                "rating_distribution": {
                    "5": 45,
                    "4": 52,
                    "3": 38,
                    "2": 15,
                    "1": 6
                }
            },
            "content_quality": {
                "relevance_score": 0.87,
                "accuracy_score": 0.91,
                "completeness_score": 0.84,
                "clarity_score": 0.89
            },
            "task_completion_rate": 0.93,
            "user_engagement": {
                "avg_session_length": 18.5,  # minutes
                "actions_per_session": 7.2,
                "return_rate": 0.68
            }
        }
    
    def get_all_metrics(self) -> Dict[str, Any]:
        """Get comprehensive metrics dashboard."""
        current_time = datetime.now()
        
        # Get metrics for different models
        model_metrics = {}
        models = ["mock-gpt-3.5-turbo", "mock-bart-large-cnn", "mock-distilbert", "mock-resnet-50"]
        
        for model in models:
            model_metrics[model] = asdict(self.calculate_performance_metrics(model))
        
        return {
            "timestamp": current_time.isoformat(),
            "system_health": self.get_system_health_metrics(),
            "latency_metrics": self.get_latency_metrics(),
            "cost_metrics": self.get_cost_metrics(),
            "quality_metrics": self.get_quality_metrics(),
            "model_performance": model_metrics,
            "summary": self.get_summary_metrics()
        }
    
    def get_summary_metrics(self) -> Dict[str, Any]:
        """Get high-level summary metrics for dashboard."""
        cutoff_time = datetime.now() - timedelta(hours=24)
        
        with sqlite3.connect(self.db_path) as conn:
            cursor = conn.execute("""
                SELECT 
                    COUNT(*) as total_requests,
                    AVG(response_time) as avg_response_time,
                    SUM(CASE WHEN success = 1 THEN 1 ELSE 0 END) * 100.0 / COUNT(*) as success_rate,
                    SUM(tokens_used) as total_tokens
                FROM request_metrics 
                WHERE timestamp > ?
            """, (cutoff_time.isoformat(),))
            
            result = cursor.fetchone()
        
        if result and result[0] > 0:
            return {
                "total_requests": result[0],
                "avg_response_time": round(result[1] or 0, 3),
                "success_rate": round(result[2] or 0, 2),
                "total_tokens": result[3] or 0,
                "uptime": "99.8%",  # Mock uptime
                "active_users": 42   # Mock active users
            }
        else:
            return {
                "total_requests": 0,
                "avg_response_time": 0,
                "success_rate": 100.0,
                "total_tokens": 0,
                "uptime": "100%",
                "active_users": 0
            }
    
    def generate_report(self, format_type: str = "json") -> str:
        """Generate comprehensive metrics report."""
        metrics = self.get_all_metrics()
        
        if format_type == "json":
            return json.dumps(metrics, indent=2, default=str)
        elif format_type == "markdown":
            return self._generate_markdown_report(metrics)
        else:
            raise ValueError("Unsupported format type. Use 'json' or 'markdown'")
    
    def _generate_markdown_report(self, metrics: Dict[str, Any]) -> str:
        """Generate markdown format report."""
        report = f"""# EdTech AI Platform - Metrics Report

Generated on: {metrics['timestamp']}

## Summary Metrics

- **Total Requests (24h)**: {metrics['summary']['total_requests']:,}
- **Average Response Time**: {metrics['summary']['avg_response_time']:.3f}s
- **Success Rate**: {metrics['summary']['success_rate']:.2f}%
- **Total Tokens Used**: {metrics['summary']['total_tokens']:,}
- **System Uptime**: {metrics['summary']['uptime']}

## System Health

- **CPU Usage**: {metrics['system_health']['cpu_usage']:.1f}%
- **Memory Usage**: {metrics['system_health']['memory_usage']:.1f}%
- **Disk Usage**: {metrics['system_health']['disk_usage']:.1f}%

## Performance Metrics

### Latency Percentiles
- **P50**: {metrics['latency_metrics']['p50']:.3f}s
- **P90**: {metrics['latency_metrics']['p90']:.3f}s
- **P95**: {metrics['latency_metrics']['p95']:.3f}s
- **P99**: {metrics['latency_metrics']['p99']:.3f}s

### Cost Analysis
- **Total Cost (24h)**: ${metrics['cost_metrics']['total_cost']:.4f}
- **Cost per Request**: ${metrics['cost_metrics']['cost_per_request']:.6f}

## Quality Metrics

- **User Satisfaction**: {metrics['quality_metrics']['user_satisfaction']['avg_rating']:.1f}/5.0
- **Task Completion Rate**: {metrics['quality_metrics']['task_completion_rate']:.1%}
- **Content Accuracy**: {metrics['quality_metrics']['content_quality']['accuracy_score']:.1%}

## Model Performance

"""
        
        for model, perf in metrics['model_performance'].items():
            if perf['total_requests'] > 0:
                report += f"""### {model}
- **Accuracy**: {perf['accuracy']:.1%}
- **F1 Score**: {perf['f1_score']:.3f}
- **Avg Response Time**: {perf['avg_response_time']:.3f}s
- **Total Requests**: {perf['total_requests']:,}
- **Error Rate**: {perf['error_rate']:.1%}

"""
        
        return report


# Metrics middleware for FastAPI
class MetricsMiddleware:
    """FastAPI middleware to automatically collect metrics."""
    
    def __init__(self, collector: MetricsCollector):
        self.collector = collector
    
    async def __call__(self, request, call_next):
        start_time = time.time()
        request_id = f"req_{int(time.time() * 1000)}"
        
        try:
            response = await call_next(request)
            success = 200 <= response.status_code < 400
            error_message = None
        except Exception as e:
            success = False
            error_message = str(e)
            response = None
        
        end_time = time.time()
        processing_time = end_time - start_time
        
        # Record metrics
        metrics = RequestMetrics(
            request_id=request_id,
            endpoint=str(request.url.path),
            timestamp=datetime.now(),
            response_time=processing_time,
            tokens_used=0,  # Will be updated by individual services
            success=success,
            error_message=error_message,
            user_id=request.headers.get("user-id"),
            model_used="unknown",
            input_size=0,
            output_size=0
        )
        
        self.collector.record_request(metrics)
        
        if response:
            return response
        else:
            raise Exception(error_message)