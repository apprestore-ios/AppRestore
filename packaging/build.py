#!/usr/bin/env python3
"""Сборка релиза «AppRestore IOS».

Использование:  python3 packaging/build.py <версия> <папка IPA_Downloader> <куда положить>
Собирает папку и zip-архив для Windows (AppRestore.exe + утилиты + каталог).
"""
import os, shutil, stat, subprocess, sys, zipfile

VER, IPAD, OUT = sys.argv[1], sys.argv[2], sys.argv[3]
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PKG = os.path.join(ROOT, "packaging")
NAME = "AppRestore IOS"
SLUG = "AppRestore"


def go_build(goos, goarch, out):
    env = dict(os.environ, GOOS=goos, GOARCH=goarch, CGO_ENABLED="0")
    gui = " -H windowsgui" if goos == "windows" else ""  # на Windows без чёрного окна командной строки
    subprocess.check_call(["go", "build", "-trimpath", "-ldflags", f"-s -w{gui} -X main.AppVersion={VER}", "-o", out, "."], cwd=ROOT, env=env)


def copy_files(dst):
    os.makedirs(dst, exist_ok=True)
    shutil.copy(os.path.join(IPAD, "Files", "AppsList.txt"), dst)
    shutil.copy(os.path.join(ROOT, "catalog.txt"), dst)


def copy_main(dst, arch_dirs):
    for a in arch_dirs:
        shutil.copytree(os.path.join(IPAD, "MainApp", a), os.path.join(dst, "MainApp", a), dirs_exist_ok=True)
        for f in os.listdir(os.path.join(dst, "MainApp", a)):
            p = os.path.join(dst, "MainApp", a, f)
            os.chmod(p, os.stat(p).st_mode | stat.S_IXUSR | stat.S_IXGRP | stat.S_IXOTH)


def licenses(dst):
    shutil.copy(os.path.join(ROOT, "LICENSE"), dst)
    shutil.copy(os.path.join(IPAD, "LICENSE"), os.path.join(dst, "LICENSE-IPA_Downloader"))


def zipdir(src, zpath, base):
    with zipfile.ZipFile(zpath, "w", zipfile.ZIP_DEFLATED) as z:
        for dp, dn, fn in os.walk(src):
            for name in dn + fn:
                p = os.path.join(dp, name)
                arc = os.path.join(base, os.path.relpath(p, src))
                info = zipfile.ZipInfo.from_file(p, arc)
                info.external_attr = (os.stat(p).st_mode & 0xFFFF) << 16
                if name == NAME + ".exe":  # старый «мост» прячем: в Windows у файла атрибут «скрытый», чтобы людей не путал второй .exe
                    info.create_system = 0
                    info.external_attr = 0x02
                if os.path.isdir(p):
                    z.writestr(info, b"")
                else:
                    info.compress_type = zipfile.ZIP_DEFLATED
                    with open(p, "rb") as fh:
                        z.writestr(info, fh.read())


shutil.rmtree(OUT, ignore_errors=True)
os.makedirs(OUT)
tmp = os.path.join(OUT, ".bin")
os.makedirs(tmp)

# ---------- иконка и сведения для .exe ----------
def make_syso():
    import shutil as sh
    import glob
    def find(n):
        if sh.which(n): return sh.which(n)
        c = sorted(glob.glob("/usr/lib/llvm-*/bin/" + n) + glob.glob("/usr/bin/" + n + "-*"))
        return c[-1] if c else None
    RC, CVT = find("llvm-rc"), find("llvm-cvtres")
    if not (RC and CVT):
        print("llvm-rc не найден — .exe будет без иконки"); return None
    tmpd = os.path.join(OUT, ".rc"); os.makedirs(tmpd, exist_ok=True)
    shutil.copy(os.path.join(PKG, "icon.ico"), tmpd)
    v = (VER.split(".") + ["0", "0", "0"])[:3]
    rc = f"""#pragma code_page(65001)
1 ICON "icon.ico"
1 VERSIONINFO
FILEVERSION {v[0]},{v[1]},{v[2]},0
PRODUCTVERSION {v[0]},{v[1]},{v[2]},0
BEGIN
  BLOCK "StringFileInfo"
  BEGIN
    BLOCK "041904B0"
    BEGIN
      VALUE "CompanyName", "AppRestore IOS"
      VALUE "FileDescription", "AppRestore IOS — возврат приложений на iPhone"
      VALUE "ProductName", "AppRestore IOS"
      VALUE "ProductVersion", "{VER}"
      VALUE "FileVersion", "{VER}"
      VALUE "LegalCopyright", "MIT"
    END
  END
  BLOCK "VarFileInfo"
  BEGIN
    VALUE "Translation", 0x419, 1200
  END
END
"""
    open(os.path.join(tmpd, "app.rc"), "w", encoding="utf-8").write(rc)
    subprocess.check_call([RC, "/C", "65001", "/FO", "app.res", "app.rc"], cwd=tmpd)
    dst = os.path.join(ROOT, "rsrc_windows_amd64.syso")
    subprocess.check_call([CVT, "/MACHINE:X64", "/OUT:" + dst, os.path.join(tmpd, "app.res")])
    shutil.rmtree(tmpd)
    return dst

syso = make_syso()

# ---------- Windows ----------
for goos, arch_dir, exe in [("windows", "windows_amd64", SLUG + ".exe")]:
    d = os.path.join(OUT, f"{SLUG}-{VER}-{goos}")
    os.makedirs(d)
    go_build(goos, "amd64", os.path.join(d, exe))
    copy_main(d, [arch_dir])
    copy_files(os.path.join(d, "Files"))
    licenses(d)
    zipdir(d, os.path.join(OUT, f"{SLUG}-{VER}-{goos}.zip"), f"{SLUG}-{VER}-{goos}")

shutil.rmtree(tmp)
if syso and os.path.exists(syso):
    os.remove(syso)
print("готово:", OUT)
