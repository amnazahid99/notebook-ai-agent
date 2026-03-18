import json

def load_notebook(filepath: str) -> dict:
    with open(filepath, 'r', encoding='utf-8') as f:
        return json.load(f)

def extract_cells(notebook: dict) -> list:
    cells = []
    for cell in notebook.get('cells', []):
        cell_type = cell.get('cell_type')
        source = ''.join(cell.get('source', []))
        if cell_type == 'markdown':
            cells.append({'type': 'markdown', 'source': source})
        elif cell_type == 'code':
            outputs = extract_outputs(cell.get('outputs', []))
            cells.append({'type': 'code', 'source': source, 'outputs': outputs})
    return cells

def extract_outputs(outputs: list) -> list:
    result = []
    for output in outputs:
        output_type = output.get('output_type')
        if output_type in ('stream', 'display_data', 'execute_result'):
            text = output.get('text', [])
            if isinstance(text, list):
                text = ''.join(text)
            if text:
                result.append({'kind': 'text', 'content': text})
            data = output.get('data', {})
            if 'image/png' in data:
                result.append({'kind': 'image', 'content': data['image/png']})
        elif output_type == 'error':
            tb = '\n'.join(output.get('traceback', []))
            result.append({'kind': 'error', 'content': tb})
    return result
