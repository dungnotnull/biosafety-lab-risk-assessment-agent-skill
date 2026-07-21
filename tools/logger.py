"""
logger.py — Skill 186: biosafety-lab-risk-assessment
Production-grade structured logging system with JSON output, context preservation,
and performance metrics tracking.

Usage:
    from tools.logger import get_logger, log_context, LogContext

    logger = get_logger("skill_execution")
    logger.info("Starting skill execution", skill_name="sub-core-analysis", invocation_id="abc-123")

    with LogContext("skill_name", "sub-core-analysis"):
        logger.info("This log entry includes the skill_name context automatically")
"""
import json
import logging
import sys
import time
import uuid
from datetime import datetime
from enum import Enum
from pathlib import Path
from typing import Any, Dict, List, Optional
from contextlib import contextmanager
from threading import local

_thread_local = local()


class LogLevel(Enum):
    """Log levels matching Python logging module."""
    DEBUG = logging.DEBUG
    INFO = logging.INFO
    WARN = logging.WARNING
    ERROR = logging.ERROR
    CRITICAL = logging.CRITICAL


class LogCategory(Enum):
    """Log categories for filtering and routing."""
    SKILL_EXECUTION = "skill_execution"
    GATE_CHECKS = "gate_checks"
    SOURCE_ACCESS = "source_access"
    ERRORS = "errors"
    PERFORMANCE = "performance"


class MetricsCollector:
    """Collects performance metrics throughout execution."""

    def __init__(self):
        self.metrics: Dict[str, Any] = {
            "skill_invocations": {},
            "gate_checks": {},
            "source_access": {},
            "execution_times": {},
            "token_usage": {},
            "errors": []
        }

    def record_skill_invocation(self, skill_name: str, invocation_id: str, start_time: float, end_time: float, tokens_used: int):
        """Record a skill invocation with timing and token metrics."""
        if skill_name not in self.metrics["skill_invocations"]:
            self.metrics["skill_invocations"][skill_name] = []

        self.metrics["skill_invocations"][skill_name].append({
            "invocation_id": invocation_id,
            "start_time": datetime.fromtimestamp(start_time).isoformat(),
            "end_time": datetime.fromtimestamp(end_time).isoformat(),
            "duration_ms": (end_time - start_time) * 1000,
            "tokens_used": tokens_used
        })

        # Track execution times
        duration = end_time - start_time
        if skill_name not in self.metrics["execution_times"]:
            self.metrics["execution_times"][skill_name] = []
        self.metrics["execution_times"][skill_name].append(duration)

        # Track token usage
        if skill_name not in self.metrics["token_usage"]:
            self.metrics["token_usage"][skill_name] = []
        self.metrics["token_usage"][skill_name].append(tokens_used)

    def record_gate_check(self, gate_id: str, passed: bool, retry_count: int = 0, auto_fix_applied: bool = False):
        """Record a quality gate check result."""
        if gate_id not in self.metrics["gate_checks"]:
            self.metrics["gate_checks"][gate_id] = []

        self.metrics["gate_checks"][gate_id].append({
            "passed": passed,
            "retry_count": retry_count,
            "auto_fix_applied": auto_fix_applied,
            "timestamp": datetime.now().isoformat()
        })

    def record_source_access(self, source: str, success: bool, duration_ms: float, error: Optional[str] = None):
        """Record a source access attempt."""
        if source not in self.metrics["source_access"]:
            self.metrics["source_access"][source] = {
                "success_count": 0,
                "failure_count": 0,
                "total_duration_ms": 0,
                "errors": []
            }

        if success:
            self.metrics["source_access"][source]["success_count"] += 1
        else:
            self.metrics["source_access"][source]["failure_count"] += 1
            if error:
                self.metrics["source_access"][source]["errors"].append({
                    "error": error,
                    "timestamp": datetime.now().isoformat()
                })

        self.metrics["source_access"][source]["total_duration_ms"] += duration_ms

    def record_error(self, error_type: str, error_message: str, context: Optional[Dict] = None):
        """Record an error occurrence."""
        self.metrics["errors"].append({
            "error_type": error_type,
            "error_message": error_message,
            "context": context or {},
            "timestamp": datetime.now().isoformat()
        })

    def get_summary(self) -> Dict[str, Any]:
        """Get a summary of collected metrics."""
        summary = {
            "total_skill_invocations": sum(len(v) for v in self.metrics["skill_invocations"].values()),
            "total_gate_checks": sum(len(v) for v in self.metrics["gate_checks"].values()),
            "total_errors": len(self.metrics["errors"]),
            "gate_pass_rate": self._calculate_gate_pass_rate(),
            "source_success_rate": self._calculate_source_success_rate(),
            "average_execution_time_ms": self._calculate_average_execution_time(),
            "total_tokens_used": sum(sum(v) for v in self.metrics["token_usage"].values())
        }
        return summary

    def _calculate_gate_pass_rate(self) -> float:
        """Calculate the overall gate pass rate."""
        total_checks = sum(len(v) for v in self.metrics["gate_checks"].values())
        if total_checks == 0:
            return 1.0

        passed_checks = sum(
            sum(1 for check in checks if check["passed"])
            for checks in self.metrics["gate_checks"].values()
        )
        return passed_checks / total_checks if total_checks > 0 else 1.0

    def _calculate_source_success_rate(self) -> float:
        """Calculate the overall source success rate."""
        source_metrics = self.metrics["source_access"]
        total_attempts = sum(
            s["success_count"] + s["failure_count"]
            for s in source_metrics.values()
        )
        if total_attempts == 0:
            return 1.0

        total_success = sum(s["success_count"] for s in source_metrics.values())
        return total_success / total_attempts if total_attempts > 0 else 1.0

    def _calculate_average_execution_time_ms(self) -> float:
        """Calculate average skill execution time in milliseconds."""
        all_times = []
        for times in self.metrics["execution_times"].values():
            all_times.extend(times)

        if not all_times:
            return 0.0

        avg_seconds = sum(all_times) / len(all_times)
        return avg_seconds * 1000


class StructuredLogger:
    """Structured logger with JSON output and context preservation."""

    def __init__(
        self,
        name: str,
        level: LogLevel = LogLevel.INFO,
        output_dir: Optional[Path] = None,
        format_type: str = "json"
    ):
        self.name = name
        self.level = level
        self.output_dir = output_dir or Path("logs")
        self.format_type = format_type
        self.metrics = MetricsCollector()

        # Create output directory if it doesn't exist
        self.output_dir.mkdir(parents=True, exist_ok=True)

        # Setup Python logger
        self.logger = logging.getLogger(name)
        self.logger.setLevel(level.value)

        # Clear existing handlers
        self.logger.handlers.clear()

        # Console handler
        console_handler = logging.StreamHandler(sys.stdout)
        console_handler.setLevel(level.value)
        console_handler.setFormatter(self._get_formatter())
        self.logger.addHandler(console_handler)

        # File handler
        log_file = self.output_dir / f"{name}.log"
        file_handler = logging.FileHandler(log_file, encoding="utf-8")
        file_handler.setLevel(level.value)
        file_handler.setFormatter(self._get_formatter())
        self.logger.addHandler(file_handler)

    def _get_formatter(self) -> logging.Formatter:
        """Get the appropriate formatter based on format_type."""
        if self.format_type == "json":
            return JsonFormatter()
        else:
            return logging.Formatter(
                "%(asctime)s - %(name)s - %(levelname)s - %(message)s"
            )

    def _build_log_entry(
        self,
        level: LogLevel,
        message: str,
        category: LogCategory = LogCategory.SKILL_EXECUTION,
        **kwargs
    ) -> Dict[str, Any]:
        """Build a structured log entry."""
        entry = {
            "timestamp": datetime.now().isoformat(),
            "level": level.name,
            "logger": self.name,
            "category": category.value,
            "message": message,
            "context": self._get_thread_context(),
            **kwargs
        }
        return entry

    def _get_thread_context(self) -> Dict[str, Any]:
        """Get thread-local context."""
        return getattr(_thread_local, "context", {})

    def _log(self, level: LogLevel, message: str, category: LogCategory = LogCategory.SKILL_EXECUTION, **kwargs):
        """Internal logging method."""
        if level.value < self.level.value:
            return

        entry = self._build_log_entry(level, message, category, **kwargs)

        if self.format_type == "json":
            self.logger.log(level.value, json.dumps(entry))
        else:
            self.logger.log(level.value, f"[{category.value}] {message}")

        # Track errors
        if level in (LogLevel.ERROR, LogLevel.CRITICAL):
            self.metrics.record_error(
                error_type=kwargs.get("error_type", "unknown"),
                error_message=message,
                context=kwargs
            )

    def debug(self, message: str, **kwargs):
        """Log debug message."""
        self._log(LogLevel.DEBUG, message, **kwargs)

    def info(self, message: str, **kwargs):
        """Log info message."""
        self._log(LogLevel.INFO, message, **kwargs)

    def warn(self, message: str, **kwargs):
        """Log warning message."""
        self._log(LogLevel.WARN, message, **kwargs)

    def error(self, message: str, **kwargs):
        """Log error message."""
        self._log(LogLevel.ERROR, **kwargs)

    def critical(self, message: str, **kwargs):
        """Log critical message."""
        self._log(LogLevel.CRITICAL, message, **kwargs)

    def get_metrics_summary(self) -> Dict[str, Any]:
        """Get the metrics summary."""
        return self.metrics.get_summary()

    def get_full_metrics(self) -> Dict[str, Any]:
        """Get the full metrics data."""
        return self.metrics.metrics


class JsonFormatter(logging.Formatter):
    """JSON formatter for structured logging."""

    def format(self, record: logging.LogRecord) -> str:
        """Format log record as JSON."""
        log_entry = {
            "timestamp": datetime.fromtimestamp(record.created).isoformat(),
            "level": record.levelname,
            "logger": record.name,
            "message": record.getMessage(),
            "module": record.module,
            "function": record.funcName,
            "line": record.lineno
        }

        # Add extra fields from record
        if hasattr(record, "context"):
            log_entry["context"] = record.context

        # Add exception info if present
        if record.exc_info:
            log_entry["exception"] = self.formatException(record.exc_info)

        return json.dumps(log_entry)


# Global logger registry
_loggers: Dict[str, StructuredLogger] = {}


def get_logger(
    name: str,
    level: LogLevel = LogLevel.INFO,
    output_dir: Optional[Path] = None,
    format_type: str = "json"
) -> StructuredLogger:
    """Get or create a logger with the specified configuration."""
    if name not in _loggers:
        _loggers[name] = StructuredLogger(
            name=name,
            level=level,
            output_dir=output_dir,
            format_type=format_type
        )
    return _loggers[name]


@contextmanager
def LogContext(key: str, value: Any):
    """Context manager for adding context to log entries."""
    if not hasattr(_thread_local, "context"):
        _thread_local.context = {}

    previous_value = _thread_local.context.get(key)
    _thread_local.context[key] = value

    try:
        yield
    finally:
        if previous_value is None:
            _thread_local.context.pop(key, None)
        else:
            _thread_local.context[key] = previous_value


def log_function(func):
    """Decorator to log function execution timing and parameters."""
    logger = get_logger("function_calls")

    def wrapper(*args, **kwargs):
        start_time = time.time()
        func_name = func.__name__

        logger.debug(f"Starting function: {func_name}", function=func_name, args=str(args), kwargs=str(kwargs))

        try:
            result = func(*args, **kwargs)
            end_time = time.time()

            logger.debug(
                f"Completed function: {func_name}",
                function=func_name,
                duration_ms=(end_time - start_time) * 1000,
                success=True
            )

            return result
        except Exception as e:
            end_time = time.time()
            logger.error(
                f"Error in function: {func_name}",
                function=func_name,
                duration_ms=(end_time - start_time) * 1000,
                error_type=type(e).__name__,
                error_message=str(e)
            )
            raise

    return wrapper


def get_session_id() -> str:
    """Generate or retrieve a unique session ID."""
    if not hasattr(_thread_local, "session_id"):
        _thread_local.session_id = str(uuid.uuid4())
    return _thread_local.session_id


def get_invocation_id() -> str:
    """Generate or retrieve a unique invocation ID."""
    if not hasattr(_thread_local, "invocation_id"):
        _thread_local.invocation_id = str(uuid.uuid4())
    return _thread_local.invocation_id


def reset_invocation_id():
    """Reset the invocation ID for a new skill invocation."""
    _thread_local.invocation_id = str(uuid.uuid4())


# Convenience functions for common logging scenarios
def log_skill_start(skill_name: str, inputs: Dict[str, Any]):
    """Log the start of a skill invocation."""
    logger = get_logger("skill_execution")
    logger.info(
        f"Starting skill: {skill_name}",
        category=LogCategory.SKILL_EXECUTION,
        skill_name=skill_name,
        invocation_id=get_invocation_id(),
        session_id=get_session_id(),
        inputs=inputs
    )


def log_skill_complete(skill_name: str, outputs: Dict[str, Any], duration_ms: float, tokens_used: int):
    """Log the completion of a skill invocation."""
    logger = get_logger("skill_execution")
    logger.info(
        f"Completed skill: {skill_name}",
        category=LogCategory.SKILL_EXECUTION,
        skill_name=skill_name,
        invocation_id=get_invocation_id(),
        session_id=get_session_id(),
        duration_ms=duration_ms,
        tokens_used=tokens_used,
        outputs=outputs
    )

    # Record metrics
    logger.metrics.record_skill_invocation(
        skill_name=skill_name,
        invocation_id=get_invocation_id(),
        start_time=time.time() - (duration_ms / 1000),
        end_time=time.time(),
        tokens_used=tokens_used
    )


def log_gate_check(gate_id: str, passed: bool, retry_count: int = 0, auto_fix_applied: bool = False):
    """Log a quality gate check."""
    logger = get_logger("gate_checks")
    logger.info(
        f"Gate check: {gate_id} - {'PASSED' if passed else 'FAILED'}",
        category=LogCategory.GATE_CHECKS,
        gate_id=gate_id,
        passed=passed,
        retry_count=retry_count,
        auto_fix_applied=auto_fix_applied,
        invocation_id=get_invocation_id()
    )

    # Record metrics
    logger.metrics.record_gate_check(gate_id, passed, retry_count, auto_fix_applied)


def log_source_access(source: str, success: bool, duration_ms: float, error: Optional[str] = None):
    """Log a source access attempt."""
    logger = get_logger("source_access")
    level = LogLevel.INFO if success else LogLevel.WARN
    logger._log(
        level=level,
        message=f"Source access: {source} - {'SUCCESS' if success else 'FAILED'}",
        category=LogCategory.SOURCE_ACCESS,
        source=source,
        success=success,
        duration_ms=duration_ms,
        error=error,
        invocation_id=get_invocation_id()
    )

    # Record metrics
    logger.metrics.record_source_access(source, success, duration_ms, error)


if __name__ == "__main__":
    # Example usage
    logger = get_logger("test", output_dir=Path("logs"))

    logger.info("Test message", extra_data={"key": "value"})

    with LogContext("skill_name", "sub-core-analysis"):
        logger.info("Message with context")

    log_skill_start("sub-core-analysis", {"lab_inventory": {}})
    log_gate_check("G1", True, retry_count=0)
    log_source_access("WHO LBM", True, 125.5)
    log_skill_complete("sub-core-analysis", {"result": "OK"}, 1500.0, 3200)

    print("\n=== Metrics Summary ===")
    print(json.dumps(logger.get_metrics_summary(), indent=2))
