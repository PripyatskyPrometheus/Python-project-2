CLI:
- Шифрование: `python -m digram_subst encrypt --key key_ru.txt --in plain_ru.txt --out cipher_ru.txt`
- Дешифрование: `python -m digram_subst decrypt --key key_ru.txt --in cipher_ru.txt --out plain_ru.txt`

Генерация полного ключа для русского алфавита (33×33):`python -m digram_subst make-key --key dummy.txt --out examples/key_ru.txt`

Опция `--key` игнорируется в этом режиме, но обязательна для единообразия интерфейса.

Проверка:
```
python -m digram_subst make-key --key dummy.txt --out examples/key_ru.txt
python -m digram_subst encrypt --key examples/key_ru.txt --in examples/plain_ru.txt --out examples/cipher_ru.txt
python -m digram_subst decrypt --key examples/key_ru.txt --in examples/cipher_ru.txt --out examples/decrypted_ru.txt
```




