from csclasses import TargetHost, WebProbe, SshProbe, ConfusedProbe


def main() -> None:
    target = TargetHost(
        "training-lab",
        {
            22: "ssh",
            80: "http",
            443: "tls",
        },
    )

    probes = [WebProbe(), SshProbe(), ConfusedProbe()]
    ports = [22, 80, 443, 9999]

    print("\n=== ConfusedProbe MRO ===")
    print([cls.__name__ for cls in ConfusedProbe.mro()])

    print("\n=== Probe Results ===")
    for probe in probes:
        for port in ports:
            result = probe.run(target, port)
            print(
                f"{probe.__class__.__name__} | "
                f"port={result.port} | "
                f"ok={result.ok} | "
                f"banner={result.banner} | "
                f"detail={result.detail}"
            )


if __name__ == "__main__":
    main()
