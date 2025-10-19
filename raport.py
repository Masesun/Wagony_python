import os

def generate_report(output_dir, report_file):
    try:
        # Lista wyników
        results = []

        # Iteracja po plikach w katalogu wyjściowym
        for filename in sorted(os.listdir(output_dir)):
            file_path = os.path.join(output_dir, filename)

            # Odczytanie zawartości pliku z poprawnym kodowaniem
            with open(file_path, 'r', encoding='utf-8', errors='replace') as f:
                content = f.read().strip()
                # Zakładamy format: n, d, a, b, wynik (każda wartość w nowej linii)
                try:
                    params = content.split("\n")
                    n = params[0]
                    d = params[1]
                    a = params[2]
                    b = params[3]
                    wynik = params[4]
                    results.append((filename, n, d, a, b, wynik))
                except IndexError:
                    results.append((filename, "Błąd", "Błąd", "Błąd", "Błąd", "Błąd"))

        # Tworzenie raportu HTML
        with open(report_file, 'w', encoding='utf-8') as report:
            report.write(
                """
                <html>
                <head>
                    <title>Raport Wyników</title>
                    <style>
                        body {
                            font-family: Arial, sans-serif;
                            background-color: #f0f0f0;
                            color: #333;
                        }
                        h1 {
                            text-align: center;
                            color: #4CAF50;
                        }
                        table {
                            margin: 0 auto;
                            border-collapse: collapse;
                            width: 80%;
                            background-color: #fff;
                        }
                        th, td {
                            border: 1px solid #ddd;
                            padding: 8px;
                            text-align: center;
                        }
                        th {
                            background-color: #4CAF50;
                            color: white;
                        }
                        tr:nth-child(even) {
                            background-color: #f2f2f2;
                        }
                        tr:hover {
                            background-color: #ddd;
                        }
                    </style>
                </head>
                <body>
                <h1>Raport Wyników</h1>
                <table>
                    <tr>
                        <th>Plik</th>
                        <th>n</th>
                        <th>d</th>
                        <th>a</th>
                        <th>b</th>
                        <th>Koszt połączenia</th>
                    </tr>
                """
            )

            for filename, n, d, a, b, wynik in results:
                report.write(
                    f"<tr><td>{filename}</td><td>{n}</td><td>{d}</td><td>{a}</td><td>{b}</td><td>{wynik}</td></tr>\n"
                )

            report.write("</table>\n</body></html>\n")
        print(f"Raport wygenerowany: {report_file}")

    except Exception as e:
        print(f"Błąd podczas generowania raportu: {e}")

if __name__ == "__main__":
    output_dir = "out"
    report_file = "raport.html"

    if not os.path.exists(output_dir):
        print("Katalog wyjściowy nie istnieje.")
    else:
        generate_report(output_dir, report_file)
