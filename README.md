# Aim

A language for people, built from the ground up, in which new words can be worked out and never need rote learning. Start with **[the language](language/README.md)**.

The rest of this repository is its evidence base:

# Grammar Atlas

A comparative catalogue of how languages encode meaning. Our first goal is to identify which grammatical operations need independent explanations. The longer-term experiment is to build a language from tested rules and measure how well people and machines can use it.

**Edition 0.2** · 69 editorial tests · 387 database features · 3,141 sound labels · 2 independent reviewer packets ready, no reviews received.

[Project charter](docs/PROJECT.md) · [Current investigation](rounds/001/START.md) · [Contributing](CONTRIBUTING.md) · [Data credits](data/CREDITS.md)

## Start here

If you downloaded the repository ZIP, open **dist/Grammar-Atlas.html** in a browser. For a Git checkout, use Python 3.10 or newer from the repository root. The core tools need no package installation, network, tokens or external accounts.

```sh
python project.py build
python tools/packets.py
python -m unittest discover -s tests
```

The build checks source hashes, catalogue IDs, links between records and submitted review files. It writes the offline browser and combined JSON to dist/. The packet script prepares separate Opus and Helium ZIPs. On Windows, py -3 can replace python.

## Run the first collaboration

**Question:** If an object moves uphill or disappears behind a screen, does the speaker have to choose a different word for “that”? Aleut is the shared test. Abui supplies a second comparison. Positive database entries alone cannot tell us whether the two distinctions vary independently.

1. Start two fresh conversations. Attach only the corresponding Round-001 ZIP in each. Paste the prompt below.
2. Save both reviewers’ files separately. Put Opus’s 001-060.json and 001-061.json in reviews/opus/ and Helium’s pair in reviews/helium/. Wait for both before sharing their conclusions.
3. Run `python project.py check`. Inspect the evidence even if recommendations agree. Record your editorial decisions separately. See [the review procedure](CONTRIBUTING.md).

> Read START.md first. Complete Round 001 independently using the evidence packet. Check cited sources where you have access and state exactly what you could verify. Try to disprove each proposed operation. Return the two requested JSON files. Leave unresolved claims open.

## Repository map

| Path | Authoritative contents |
|---|---|
| [catalog/tests](catalog/tests) | One editable JSON file per test. Start with [060](catalog/tests/060.json) and [061](catalog/tests/061.json). |
| [catalog/reading.json](catalog/reading.json) | Reading keys, labels and URLs |
| [catalog/comparisons.json](catalog/comparisons.json) | 13 selected Grambank IDs. Sanskrit remains unmatched. |
| [data](data) | Compressed source tables, original notices and SHA-256 manifest |
| [language](language) | The design of Aim: proposals and decisions |
| [web](web) | HTML, styling and browser logic |
| [rounds](rounds) | Assignment, reviewer instructions and response template |
| [reviews](reviews) and [decisions](decisions) | Independent submissions and human adjudication |
| [tools](tools) and [tests](tests) | Packet generator, optional browser check and automated tests |
| dist/ | Generated local outputs, excluded from Git |

## Make your first commit

After extracting the ZIP, open a terminal in the folder containing this README. Run the build and tests above, then

```sh
git init -b main
git add .
git status --short
git commit -m "Start Grammar Atlas with 69 tests and independent review round 001"
```

Create an empty remote repository when ready. Connect it using your host’s instructions. The included workflow checks pushes and pull requests and produces a downloadable build. It does not deploy a site. To share the offline browser directly, attach the generated HTML as a release asset.

## Interpretation and rights

The source databases use different questions, samples and units. Totals cannot be added into a number of universal operations. A broad language label does not establish usage in a particular period. Consult [the data guide](docs/DATA.md) before making comparisons.

Included datasets retain their upstream terms. [Credits and licences](data/CREDITS.md) apply to those materials. No general licence has been chosen for the original code and editorial writing. Choose one before inviting public reuse.
