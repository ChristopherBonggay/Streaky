from setuptools import setup

APP = ['main.py']
DATA_FILES = [
    ('', ['streaky_icon.png', 'streaky_icon_white.svg']),
]
OPTIONS = {
    'argv_emulation': False,
    'plist': {
        'LSUIElement': True,           # Hides the app from the Dock (menu bar only)
        'CFBundleName': 'Streaky',
        'CFBundleDisplayName': 'Streaky',
        'CFBundleIdentifier': 'com.yourname.streaky',
        'CFBundleVersion': '1.0.0',
        'NSAppleEventsUsageDescription': 'Streaky needs Calendar access to log your streak.',
        'NSCalendarsUsageDescription': 'Streaky needs Calendar access to log your streak.',
    },
    'packages': ['rumps'],
}

setup(
    app=APP,
    data_files=DATA_FILES,
    options={'py2app': OPTIONS},
    setup_requires=['py2app'],
)
