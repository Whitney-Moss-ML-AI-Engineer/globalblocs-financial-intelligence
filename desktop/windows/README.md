# GlobalBLOCS Investment Intelligence — Windows Desktop

Electron desktop shell + local FastAPI research service. The first milestone is read-only.

## Build on Windows 10/11 x64
Requirements: Node.js 20+, Python 3.11+, npm, PowerShell.

```powershell
npm install
npm run build:backend
npm run dist:win
```

Installer output: `release/GlobalBLOCS-Investment-Setup-x64.exe`.

The NSIS wizard allows installation-directory selection, creates Start Menu and desktop shortcuts, and registers an uninstaller. The Python API is packaged into a standalone executable, so end users do not need Python installed.

## Security
The renderer has no Node integration; context isolation and sandboxing are enabled. The local API binds only to 127.0.0.1. No broker credentials are collected. This build cannot submit, modify, or cancel orders. Add code signing before public distribution; unsigned Windows installers may trigger SmartScreen warnings.

Build the backend on Windows for the target architecture. Generated executables and installers are intentionally excluded from Git.

## Expected-return planner and daily inbox
The dashboard includes an editable starting value, $5,000 contribution amount, quarterly contribution schedule (four deposits by default), $75,000 target, and downside/base/upside probability-weighted projections at 1, 3 and 5 years. The sample scenario assumptions (-10% / +6% / +12%) are illustrative only, not market forecasts. The default model stops contributions after the selected contribution period.

The daily inbox currently reports data-connection status and will not invent opportunities. A live candidate feed requires licensed market data, validated models and source lineage. Phone push requires a mobile client and APNs/FCM credentials; this is not part of the current Windows-only build.
