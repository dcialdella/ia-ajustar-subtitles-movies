import re
from datetime import datetime, timedelta

def subtract_seconds(time_str, seconds_to_subtract):
    # Formato SRT: HH:MM:SS,mmm
    # Python usa . para microsegundos en %f
    time_str_dot = time_str.replace(',', '.')
    
    # Parsear tiempo
    t = datetime.strptime(time_str_dot, "%H:%M:%S.%f")
    
    # Crear un objeto datetime base para evitar problemas de fecha
    base_date = datetime(2000, 1, 1, t.hour, t.minute, t.second, t.microsecond)
    
    # Restar el tiempo
    new_dt = base_date - timedelta(seconds=seconds_to_subtract)
    
    # Si el resultado es antes del inicio del día base
    if new_dt.day < 1 or new_dt.year < 2000:
        return "00:00:00,000"
    
    # Devolver con formato SRT (HH:MM:SS,mmm)
    return new_dt.strftime("%H:%M:%S,%f")[:-3].replace('.', ',')

def process_srt(input_file, output_file):
    # Usamos latin-1 para leer ya que el archivo original parece tener esa codificación (caracteres como )
    with open(input_file, 'r', encoding='latin-1') as f:
        content = f.read()

    # Patrón para encontrar las líneas de tiempo: 00:00:57,326 --> 00:01:02,237
    pattern = r'(\d{2}:\d{2}:\d{2},\d{3}) --> (\d{2}:\d{2}:\d{2},\d{3})'

    def replace_times(match):
        start_time = subtract_seconds(match.group(1), 17)
        end_time = subtract_seconds(match.group(2), 17)
        return f"{start_time} --> {end_time}"

    new_content = re.sub(pattern, replace_times, content)

    with open(output_file, 'w', encoding='utf-8') as f:
        f.write(new_content)

if __name__ == "__main__":
    process_srt('Cold.Storage.2026.1080p.TS.HEVC.AC3-2.0.English-RypS.txt', 'Cold.Storage.2026.adjusted.srt')
    print("Ajuste completado.")
