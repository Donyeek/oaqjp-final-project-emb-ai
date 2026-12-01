"""Offline checks for formatting and error handling, separate from Watson tests."""
import unittest
from unittest.mock import Mock, patch

import requests
from EmotionDetection import emotion_detector
from server import app


class TestLocalBehavior(unittest.TestCase):
    """Exercise the actual application with controlled upstream responses."""

    def test_blank_input(self):
        for text in ('', '   ', None):
            self.assertTrue(all(value is None for value in emotion_detector(text).values()))

    @patch('EmotionDetection.emotion_detection.requests.post')
    def test_http_400(self, post):
        post.return_value = Mock(status_code=400)
        self.assertTrue(all(value is None for value in emotion_detector('invalid').values()))

    @patch('EmotionDetection.emotion_detection.requests.post')
    def test_scores(self, post):
        scores = {'anger': 0.1, 'disgust': 0.2, 'fear': 0.3, 'joy': 0.9, 'sadness': 0.4}
        response = Mock(status_code=200)
        response.json.return_value = {'emotionPredictions': [{'emotion': scores}]}
        post.return_value = response
        self.assertEqual(emotion_detector('hello'), {**scores, 'dominant_emotion': 'joy'})

    def test_interface_and_blank_route(self):
        client = app.test_client()
        self.assertEqual(client.get('/').status_code, 200)
        for url in ('/emotionDetector', '/emotionDetector?textToAnalyze=%20'):
            self.assertEqual(client.get(url).text, 'Invalid text! Please try again!')

    @patch('server.emotion_detector', side_effect=requests.ConnectionError('offline'))
    def test_service_failure(self, _detector):
        with self.assertLogs(app.logger, level='ERROR'):
            response = app.test_client().get('/emotionDetector?textToAnalyze=hello')
        self.assertEqual(response.status_code, 503)
        self.assertIn('unavailable', response.text)


if __name__ == '__main__':
    unittest.main()
