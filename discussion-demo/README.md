# CDSS discussion demo

Local teaching demonstration for the five-minute discussion slot. It contains four synthetic Synthea FHIR backgrounds, authored teaching notes, a local model simulator, and an inspectable four-role comparison workflow.

- [Complete editable source and the Arabic platform guides](CDSS_Demo_Source.zip)
- [Official runtime download manifest](runtime_downloads.json)
- [Offline kit and source package SHA-256 checksums](OFFLINE_KIT_SHA256SUMS.txt)
- [Verification record](Verification_AR.md)

Extract the source archive and open `INSTALL_WINDOWS_AR.html` or `INSTALL_MAC_AR.html`. The platform guide describes the complete offline bundle and the option to prepare the source through PyPI. `tools/fetch_runtime.py` can reconstruct either platform wheelhouse from this pinned manifest. The demonstration service binds to the local computer.
