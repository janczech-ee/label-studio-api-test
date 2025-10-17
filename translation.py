import json

def is_inside_range(start, end, ranges):
    for b_start, b_end in ranges:
        if start >= b_start and end <= b_end:
            return True
    return False

def filter_speaker_b(input_file, output_file, in_memory_input=False, include_entities=True):
    if in_memory_input:
        data = json.loads(input_file)
    else:
        with open(input_file, 'r', encoding='utf-8') as f:
            data = json.load(f)

    words = data.get("words", [])
    entities = data.get("entities", [])

    b_ranges = [(w["start"], w["end"]) for w in words if w.get("speaker") == "B"] if include_entities else []
    filtered_words = [w for w in words if w.get("speaker") != "B"]


    filtered_entities = [
        e for e in entities if not is_inside_range(e["start"], e["end"], b_ranges)
    ] if include_entities else []

    filtered_data = {
        "words": filtered_words,
        "entities": filtered_entities
    }

    with open(output_file, 'w', encoding='utf-8') as f:
        json.dump(filtered_data, f, ensure_ascii=False, indent=2)

    print(f"Filtered data saved to {output_file}")
    

def filter_speaker_b_sentences(input_file_word_entity, input_file_sentences, output_file, in_memory_input=False, include_entities=True):
    if in_memory_input:
        data_we = json.loads(input_file_word_entity)
        data_s = json.loads(input_file_sentences)
    else:
        with open(input_file_word_entity, 'r', encoding='utf-8') as f:
            data_we = json.load(f)
        with open(input_file_sentences, 'r', encoding='utf-8') as f:
            data_s = json.load(f)
    
    

    sentences = data_s.get("sentences", [])
    words = data_we.get("words", [])
    entities = data_we.get("entities", [])

    b_sentences = [sentence["text"] for sentence in sentences if sentence.get("speaker") == "B"]
    
    filtered_data = {
        "words" : words,
        "entities": entities,
        "sentences": b_sentences
    }

    with open(output_file, 'w', encoding='utf-8') as f:
        json.dump(filtered_data, f, ensure_ascii=False, indent=2)

    print(f"Filtered data saved to {output_file}")