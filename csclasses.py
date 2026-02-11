from abc import ABC, abstractmethod
from dataclasses import dataclass
from typing import Dict, Optional

# Simulated Cyber Target

@dataclass
class Response:
    ok: bool
    banner: str
    detail: str


class TargetHost:
    def __init__(self, name: str, services: Dict[int, str]):
        self.name = name
        self.services = services

    def request(self, port: int, payload: str) -> Response:
        service = self.services.get(port)

        if service is None:
            return Response(False, "NO SERVICE", "Port closed (simulated)")

        if service == "ssh":
            if payload.startswith("AUTH "):
                return Response(True, "SSH-2.0-OpenSSH_8.9", "Auth accepted")
            return Response(False, "SSH", "Authentication required")

        if service == "http":
            if payload.startswith("GET "):
                return Response(True, "Apache/2.4", "200 OK")
            return Response(False, "HTTP", "Invalid HTTP request")

        if service == "tls":
            return Response(True, "TLSv1.3", "Certificate: CN=example.local")

        return Response(True, service.upper(), "Generic service response")

# Abstract Base Class

@dataclass
class ProbeResult:
    port: int
    ok: bool
    banner: str
    detail: str


class Probe(ABC):
    @abstractmethod
    def run(self, target: TargetHost, port: int) -> ProbeResult:
        pass

# Mixins

class LoggingMixin:
    def log(self, message: str) -> None:
        print(f"[LOG] {message}")


class RetryMixin:
    retries: int = 2

    def attempt(self, target: TargetHost, port: int, payload: str) -> Response:
        last: Optional[Response] = None

        for _ in range(self.retries + 1):
            last = target.request(port, payload)
            if last.ok:
                return last

        return last or Response(False, "NO RESPONSE", "No attempts made")


# Intentional Collision Point
class BannerGrabMixin:
    def prepare_payload(self) -> str:
        return "GET / HTTP/1.1\r\nHost: target\r\n\r\n"


class AuthMixin:
    username: str = "student"
    password: str = "password"

    def prepare_payload(self) -> str:
        return f"AUTH {self.username}:{self.password}"

# Concrete Probes

class WebProbe(LoggingMixin, RetryMixin, BannerGrabMixin, Probe):
    def run(self, target: TargetHost, port: int) -> ProbeResult:
        self.log(f"WebProbe -> {target.name}:{port}")
        payload = self.prepare_payload()
        response = self.attempt(target, port, payload)
        return ProbeResult(port, response.ok, response.banner, response.detail)


class SshProbe(LoggingMixin, RetryMixin, AuthMixin, Probe):
    def run(self, target: TargetHost, port: int) -> ProbeResult:
        self.log(f"SshProbe -> {target.name}:{port}")
        payload = self.prepare_payload()
        response = self.attempt(target, port, payload)
        return ProbeResult(port, response.ok, response.banner, response.detail)


class ConfusedProbe(LoggingMixin, RetryMixin, AuthMixin, BannerGrabMixin, Probe):
  
    def run(self, target: TargetHost, port: int) -> ProbeResult:
        self.log(f"ConfusedProbe -> {target.name}:{port} (MRO-dependent)")
        payload = self.prepare_payload()
        response = self.attempt(target, port, payload)
        return ProbeResult(port, response.ok, response.banner, response.detail)
