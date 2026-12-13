import logging
from collections import Counter

from langdetect import LangDetectException, detect

from .data_models import Params, Response

logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s | %(levelname)s | %(message)s',
)
logger = logging.getLogger(__name__)


def analyze_text(params: Params) -> Response:
    """
    Text analyzer.

    :param params: Input text and number of top words.
    :return: Text statistics:
                - word_count,
                - char_count,
                - top_words,
                - language.
    """
    chars = len(params.text)
    words = params.text.lower().split()
    word_count = len(words)
    top_words = Counter(words).most_common(params.top_n)

    language = _detect_language(params.text) if words else 'undefined'
    logger.info('Analyzed text', extra={'language': language, 'params': {'chars': chars, 'words': word_count}})

    return Response(words=word_count, chars=chars, top_words=top_words, language=language)


def _detect_language(text: str) -> str:
    """
    Определение языка текста.

    :param text: Input text.
    :return: Language code or 'undefined'.
    """
    try:
        return detect(text)
    except LangDetectException:
        logger.warning('Failed to detect language due to unsupported text', extra={'params': {'chars': len(text)}})
        return 'undefined'
