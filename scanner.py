import nmap

def scan_target(target):
    nm = nmap.PortScanner()

    try:
        nm.scan(hosts=target, arguments='-F')

        results = []

        for host in nm.all_hosts():
            for proto in nm[host].all_protocols():
                ports = nm[host][proto].keys()

                for port in sorted(ports):
                    results.append({
                        "port": port,
                        "service": nm[host][proto][port]["name"],
                        "state": nm[host][proto][port]["state"]
                    })

        return results

    except Exception as e:
        return [{
            "port": "-",
            "service": str(e),
            "state": "Error"
        }]