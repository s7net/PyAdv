# Windows: \r\n
# Linux:   \n
# Mac:     \r


def get_file_lines(path):
    out = []

    with open(path, 'r') as f:
        while True:
            lines = f.readlines(8192)

            if not lines:
                break

            out.extend(lines)

    return out


# -------------------------------

lines = get_file_lines('/var/log/syslog')

for line in lines:
    if 'error' in line.lower():
        print(line, end='')