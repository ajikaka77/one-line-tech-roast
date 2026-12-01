LINE = 'I built an app to never forget my ideas — I forgot to finish building it.'


def write_entry(path):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(LINE + '\n', encoding='utf-8')
