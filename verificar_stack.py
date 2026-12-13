import json
import subprocess

if __name__ == "__main__":
    datos = json.loads(subprocess.check_output(["docker", "compose", "config", "--format", "json"]))
    servicios = datos["services"]
    assert {"api", "interfaz"} <= servicios.keys()
    assert servicios["interfaz"]["depends_on"]["api"]["condition"] == "service_healthy"
    assert all(s.get("healthcheck") for s in servicios.values())
    assert all(p["host_ip"] == "127.0.0.1" for s in servicios.values() for p in s["ports"])
    print("Dos servicios con comprobaciones de salud y puertos locales.")
