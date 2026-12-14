# Linux and networking troubleshooting drills

SRE / DevOps interviews often have a round of "this host is slow", "this service is unreachable", "why did this
process die?". You answer it out loud, at the command line, with no AI. These drills build that habit.

**Format of each session (~1.5 h):**
1. Read about the topic only until you can answer its questions below (man pages first: `man 7 signal`,
   `man 5 proc`, `man ss`).
2. Run the commands on a real Linux box or a throwaway VM/container, and look at real output.
3. **Say the walkthrough out loud** (or record it): symptom → first command → what you look for → next step.
4. Write a short note in your own words in `docs/practice/linux-notes.md`: commands, what the output means,
   and the questions you couldn't answer.

Ask Claude to **play the interviewer** ("the API on this host is slow; I'll tell you what each command shows"),
not to explain the topic for you. Which week each drill falls in: [timeline](../timeline.md).

---

| # | Topic | Commands to be fluent with | You're ready when you can answer |
|---|---|---|---|
| D1 | Processes and signals | `ps`, `top`/`htop`, `kill`, `pgrep`, `/proc/<pid>/` | What's the difference between SIGTERM and SIGKILL, and what does Kubernetes send when it stops a pod? What is a zombie process, and how do you get rid of one? What does PID 1 have to do in a container? |
| D2 | Memory | `free -m`, `vmstat 1`, `/proc/meminfo`, `dmesg` | Why is "free" memory low on a healthy host (page cache)? What does the OOM killer do, and how do you prove it killed your process? How does this relate to a container's memory limit and `OOMKilled`? |
| D3 | CPU and load | `uptime`, `top`, `mpstat`, `pidstat` | What does load average actually count? Why can load be high while CPU is idle (I/O wait)? What is CPU throttling in a container with a CPU limit? |
| D4 | Disk and files | `df -h`, `df -i`, `du`, `lsof`, `iostat` | The disk is "full" but `du` doesn't add up: why (deleted files still open)? What happens when you run out of inodes? What does "too many open files" mean, and where is the limit set? |
| D5 | Tracing a process | `strace -p`, `lsof -p`, `journalctl -u`, `systemctl status` | A process is hung: how do you see what system call it's stuck on? How do you read a systemd unit's logs and restart policy? |
| D6 | Network: is it reachable? | `ip addr`, `ip route`, `ss -tlnp`, `curl -v`, `nc -zv`, `traceroute`/`mtr` | "Connection refused" vs "connection timed out": what does each tell you? How do you check what's listening on a port? Walk through debugging "service A can't reach service B" from the bottom layer up. |
| D7 | Network: DNS, TLS, packets | `dig +trace`, `/etc/resolv.conf`, `openssl s_client`, `tcpdump -i any port 53` | Why does a DNS change take time to apply everywhere? How do you see the certificate a server returns? What does a TCP handshake look like in `tcpdump`, and how would you spot retransmits? Why do K8s pods do many DNS lookups (`ndots`)? |

**Done when:** you can take any one of these prompts, cold and out loud, and reach a likely cause in 10 minutes:
"the site is slow", "the pod keeps restarting", "the disk is full", "host A can't reach host B".
