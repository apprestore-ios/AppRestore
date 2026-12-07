# AppRestore IOS — возврат приложений на iPhone

Программа для Windows 10 и 11. Скачивает приложения, которые раньше были на твоём Apple ID, в том числе удалённые из App Store банки и их маскировки, и ставит их на iPhone по кабелю.

Telegram-канал: https://t.me/apprestore_ios

## Как поставить (Windows 10 и 11)

1. Скачай `AppRestore-<версия>-windows.zip` со страницы Releases.
2. Обязательно распакуй: правой кнопкой → «Извлечь всё…». Прямо из архива программа не запустится.
3. Запусти `AppRestore.exe`. Если Windows покажет синее окно — «Подробнее» → «Выполнить в любом случае».
4. При первом запуске программа поможет поставить драйвер Apple и войти в Apple ID.

Дальше программа обновляется сама: при запуске покажет «Вышла версия …» и кнопку «Обновить».

## Как опубликовать у себя на GitHub

1. Создай на github.com новый репозиторий (например, `AppRestore`), залей в него все файлы из этой папки.
2. В репозитории открой **Settings → Actions → General** и в разделе «Workflow permissions» выбери **Read and write permissions**.
3. Чтобы выпустить версию: поменяй номер в файле `VERSION` (например, `2.0.1`) и сохрани (commit) в ветку `main`. GitHub сам соберёт архивы и создаст **черновик** релиза (вкладка Releases).
4. Открой черновик, проверь и нажми **Publish release**. С этого момента программы у людей увидят новую версию и предложат обновиться.
5. Адрес репозитория для обновлений подставляется автоматически при сборке — ничего вручную менять не нужно.

Каталог приложений лежит в `catalog.txt`: поменял файл — GitHub сам проверит наличие приложений в App Store (раз в сутки и после каждого изменения).

## Где лежат файлы

- Скачанные приложения: `Пользователь/AppRestore IOS/Моя библиотека IPA`
- Журнал и отчёты: `Пользователь/AppRestore IOS/Журнал`

## Благодарности и лицензия

Проект основан на открытой программе «Дима Крохобор» (© 2026 Дмитрий Глиняный, лицензия MIT — текст в файле `LICENSE`, его нужно сохранять).

- [kda2495/IPA_Downloader](https://github.com/kda2495/IPA_Downloader): ipatool-cpp, утилиты libimobiledevice, подборка приложений (MIT)
- [Sorvigolova/ipatool-cpp-gsa](https://github.com/Sorvigolova/ipatool-cpp-gsa): вход в Apple ID и скачивание из App Store (MIT)
- [libimobiledevice](https://libimobiledevice.org): установка на iPhone (LGPL)
- [pdx15/ipatool-webGUI](https://github.com/pdx15/ipatool-webGUI): идеи интерфейса (MIT)
- [PiloTDredd/IPA_PILOTDREDD](https://github.com/PiloTDredd/IPA_PILOTDREDD): идеи диагностики
