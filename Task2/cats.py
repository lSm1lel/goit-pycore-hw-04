def get_cats_info(path):
    cats = []

    try:
        with open(path, "r", encoding="utf-8") as file:
            for line in file:
                line = line.strip()

                if not line:
                    continue

                try:
                    cat_id, name, age = line.split(",")

                    cat = {
                        "id": cat_id,
                        "name": name,
                        "age": age
                    }

                    cats.append(cat)

                except ValueError:
                    print("Некоректний формат даних у файлі.")
                    return []

        return cats

    except FileNotFoundError:
        print("Файл не знайдено.")
        return []