3A. Process System Calls (3a.py)
import os
import sys

def main():
    print(f"Parent PID: {os.getpid()}", flush=True)
    try:
        pid = os.fork()
    except OSError as error:
        print(f"fork failed: {error}", file=sys.stderr)
        return 1

    if pid == 0:
        print(f"Child PID: {os.getpid()}, "
              f"PPID: {os.getppid()}", flush=True)
        try:
            os.execlp("echo", "echo", "Child ran echo via exec")
        except OSError as error:
            print(f"exec failed: {error}", file=sys.stderr,
                  flush=True)
            os._exit(127)

    try:
        child, status = os.wait()
    except OSError as error:
        print(f"wait failed: {error}", file=sys.stderr)
        return 1

    if os.WIFEXITED(status):
        code = os.WEXITSTATUS(status)
        print(f"Child {child} exited with status {code}")
        return code
    print(f"Child {child} did not exit normally")
    return 1

if __name__ == "__main__":
    sys.exit(main())
3B. File-Copy I/O System Calls (3b.py)
import os
import sys

def copy_file(source, destination):
    src_fd = dst_fd = None
    result = 0
    operation = "open source"

    try:
        src_fd = os.open(source, os.O_RDONLY)
        operation = "open destination"
        flags = os.O_WRONLY | os.O_CREAT | os.O_EXCL
        dst_fd = os.open(destination, flags, 0o644)

        while True:
            operation = "read"
            data = os.read(src_fd, 4096)
            if not data:
                break

            offset = 0
            while offset < len(data):
                operation = "write"
                written = os.write(dst_fd, data[offset:])
                if written == 0:
                    raise OSError("write made no progress")
                offset += written

    except OSError as error:
        print(f"{operation}: {error}", file=sys.stderr)
        result = 1

    finally:
        for fd in (src_fd, dst_fd):
            if fd is not None:
                try:
                    os.close(fd)
                except OSError as error:
                    print(f"close: {error}", file=sys.stderr)
                    result = 1

    if result == 0:
        print("File copied successfully.")
    return result

if __name__ == "__main__":
    if len(sys.argv) != 3:
        print("Usage: python3 copy_demo.py source destination",
              file=sys.stderr)
        sys.exit(1)
    sys.exit(copy_file(sys.argv[1], sys.argv[2]))
3B. Execution and Verification Commands
printf "Linux\nOperating Systems\n" > source.txt
python3 3b.py source.txt destination.txt
cat destination.txt
cmp source.txt destination.txt && echo "Files match"