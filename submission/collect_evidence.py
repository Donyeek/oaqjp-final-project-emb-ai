"""Collect authentic terminal evidence when the Watson service is reachable."""
from pathlib import Path
import subprocess
import sys

ROOT = Path(__file__).resolve().parents[1]

EXAMPLES = (
    ('2b_application_creation', 'I love this new technology.'),
    ('3b_formatted_output_test', 'I am so happy I am doing this'),
    ('4b_packaging_test', 'I hate working long hours'),
)

for filename, sentence in EXAMPLES:
    commands = ('from EmotionDetection import emotion_detector\n'
                f'print(emotion_detector({sentence!r}))\nexit()\n')
    shell = subprocess.run(
        [sys.executable, '-i'], input=commands, cwd=ROOT,
        stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True, check=False,
    )
    print(shell.stdout)
    if shell.returncode or 'Traceback (most recent call last)' in shell.stdout:
        sys.exit('Watson shell check failed. Successful submission evidence was not saved.')
    content = f'Interactive shell commands executed:\n{commands}\nTerminal output:\n{shell.stdout}'
    (ROOT / 'submission' / f'{filename}.txt').write_text(content, encoding='utf-8')

completed = subprocess.run(
    [sys.executable, '-m', 'unittest', '-v', 'test_emotion_detection'], cwd=ROOT,
    capture_output=True, text=True, check=False,
)
print(completed.stdout + completed.stderr)
if completed.returncode == 0:
    (ROOT / 'submission' / '5b_unit_testing_result.txt').write_text(
        completed.stdout + completed.stderr, encoding='utf-8'
    )
sys.exit(completed.returncode)
