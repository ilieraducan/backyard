# HyperFrames (HeyGen, Apache-2.0) — HTML → MP4, бесплатно и локально

Проверено 29.12.2026 в рабочем окружении: `npx -y hyperframes@latest init demo --non-interactive --skip-skills`,
затем `cd demo && npx -y hyperframes@latest render` → MP4 10 s за ~20 s (software GL). Нужны Node 22+ и ffmpeg.
Облачный рендер / HeyGen-аккаунт / Studio НЕ используем (бесплатно только локально).

Когда применять (вместо PIL-оверлеев ov*.py), только если даёт лучше результат:
- анимированные титры и kinetic typography (Legend vs Truth, Pismo+ Reels, факт-карточки Human vs Bugs, Архивные досье);
- карточки со статистикой/датами/картами, end-cards, логотип-ревилы;
- слайдшоу из public-domain фото с движением.
Правила: шрифты — только с открытой лицензией (Google Fonts), никакой чужой музыки; итог прогонять через tools/qc/video_qc.sh.
Документация: https://hyperframes.heygen.com · исходники: github.com/heygen-com/hyperframes
