#!/usr/bin/env python3
"""Write the site under `result/`: the landing page, the history, the charts and the joined view.

    python3 scripts/gen_site.py [--repo-ref main]

Nothing it writes is committed (see `.gitignore`); the Pages workflow runs it on every deploy from
the committed `data/`, `result/` and `pins/`. The landing page, the history, the HTML copy of
every result page and the charts declared in `benchmarks/campaign.yaml` (`figures:`, `trend:`) are the
toolkit's (`campaign_toolkit.site`). The throughput charts are one page per recorded profile and
`(dtype, order)` dataset (`result/throughput-<profile>-<dtype>-<order>.html`,
`benchmarks/throughput.yaml` `variants:`, #114), linked from the landing page instead of carried
on it. The pre-#114 flat URLs (`result/throughput-<dtype>-<order>.html`) still resolve: they point
at the publication profile's page of the same dataset, which is what they showed.

The landing page is this campaign's own (#116), in the toolkit's frame (`site.write_page`). It
leads with the comparison the campaign is named for (#150): colmat against the upstream `faer` row,
with a one-line headline, one win-share tile per machine that recorded the faer row, the family x
machine matrix and the list of cells where colmat is slower than its own baseline. Then one section
per vendor (#129), MKL, OpenBLAS, AOCL, reached by tabs at the top: each has a one-line headline,
one win-share tile per machine that measured that arm (a machine without it gets no tile and the
section names it "not measured against X") and the family x machine matrix for that arm alone. "vs
the fastest of all", the per-cell minimum over every arm (#116's view), follows folded as the
strictest view, with its own tiles, a per-family table that sets it beside each vendor, and its
matrix. Then the win share across pins, one line per (machine, vendor), how the
numbers are made, and each machine's provenance and run pages, folded. Every number on it comes
from `family_matrix.py` (`by_vendor` and `tally`); the machines are whatever the data recorded, not
a list kept here. What is also this campaign's own is the four-way view: the MKL and
OpenBLAS arms (and, on AMD profiles once recorded, the AOCL arm) of the current `colmat-kernels` pages joined on the cell key by `gen_comparison.py`,
written to `result/<profile>/colmat-kernels/<rev12>-comparison.html` under the profile those pages were
recorded on (`publication_profile`), and linked from that machine's section of the landing page.
Every profile with two current arms gets its own joined view (#114): one `colmat-kernels` page per
profile, with the machine's own control arm, never a profile's view filed under another's name.

The site is not written when the pin has no current recording (`campaign_toolkit.pin_recorded`,
the same rule as `gen_index --check`): a landing page that says nothing is recorded at the pin while
the recordings sit in the history is the failure that rule exists to stop.
"""
import argparse
import html
import markdown
import pathlib
import re
import statistics
import subprocess
import sys

import yaml

from campaign_toolkit import descriptor, figures, gen_index, pin_recorded, report_run, site
from campaign_toolkit.stack import rev_file_value
from campaign_toolkit.campaign import load

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import family_matrix  # noqa: E402
import gen_comparison  # noqa: E402

ROOT = pathlib.Path(__file__).resolve().parents[1]
PIN = 'pins/colmat.rev'
SUITE = 'colmat-kernels'
# Read from the current arms' manifests, not restated here: a constant outlived the last
# publication (harness commit, toolkit commit, vendor kernel, coverage) and the reader had no
# way to tell.
LIMITATION_PREFIX = 'Known limitation: '


def limitation_text():
    """The measured suite's own stated limitation, verbatim.

    The landing page repeats what the suite declaration says instead of restating coverage in a
    second place: a constant here and the YAML bullet below it drift, and the page keeps claiming
    coverage the declaration no longer has.
    """
    data = yaml.safe_load((ROOT / 'benchmarks' / 'suites' / f'{SUITE}.yaml').read_text())
    for line in data['workloads']['known_blind_spots']:
        if line.startswith(LIMITATION_PREFIX):
            return line[len(LIMITATION_PREFIX):]
    raise SystemExit(f'FAIL {SUITE}.yaml declares no "{LIMITATION_PREFIX}" blind spot')


def current_cells():
    """(current cells, history), split by the index's own rule (see `family_matrix.collect`)."""
    descriptor.set_root(ROOT)
    found = gen_index.collect()
    return gen_index.split_pages(found['pages'], found['declared'], found['resolved'])


def publication_arms(current=None):
    """{(profile, suite): {vendor: run dir}} of the current pages, by the profile they were recorded on.

    The charts, the joined view and the landing page's links are per profile, not per site: one
    profile with current pages is not the whole publication, and a second profile's pages must be
    charted from its own runs (#114).
    """
    if current is None:
        current, _ = current_cells()
    groups = {}
    for cell in current:
        if cell['page'] is not None:
            groups.setdefault((cell['profile'], cell['suite']), {})[cell['vendor']] = cell['page']['run_dir']
    return groups


def same_revision(row, revision, length=12):
    """Whether a history row measured `revision`.

    The index keeps a committed revision in two forms (`gen_index._row`): `commit`, truncated to 12
    characters for display, and `library_commit`, the manifest's full sha. `control_arm` is handed
    the full sha from the run's manifest, so comparing that with `row['commit']` directly matches
    nothing and lets a page at the pin through as the "other revision" control -- a re-run, which
    the campaign rejects. Compare the two the way `gen_index.pin_status` compares a pin: by prefix,
    truncated to the index's display width, so either form of either side works.
    """
    measured = str(row.get('library_commit') or row.get('commit') or '').lower()
    wanted = str(revision or '').lower()
    width = min(length, len(measured), len(wanted))
    return width > 0 and measured[:width] == wanted[:width]


def control_arm(profile, suite, revision, history=None):
    """The newest MKL arm of another revision in one profile's suite: the unchanged row's control.

    `r['suite']` is the suite's current id (the index reads runs recorded under `faer-kernels` into
    this suite's cell), so the history includes them. The control must come from the same machine:
    another profile's MKL arm is not this machine's baseline. It must also come from another
    revision, which is what makes it a control at all -- a second page at the pin is a re-run, and
    joining it would claim "the unchanged row between two recordings" where nothing changed
    (`same_revision`).
    """
    if history is None:
        _current, history = current_cells()
    earlier = [r for r in history if r['profile'] == profile and r['suite'] == suite
               and r['vendor'] == 'mkl' and not same_revision(r, revision)]
    return earlier[0]['run_dir'] if earlier else None


def current_arms():
    """{vendor: run dir} of the publication's current `colmat-kernels` pages, and its control arm."""
    current, history = current_cells()
    for (profile, suite), arms in publication_arms(current).items():
        if suite == SUITE:
            revision = load(arms['mkl'] / 'run.yaml')['library']['commit'] if 'mkl' in arms else None
            return arms, control_arm(profile, suite, revision, history)
    return {}, None


def publication_profile(arms):
    """The profile the current `colmat-kernels` arms were recorded on, or None without one.

    The joined view, the throughput charts and the suite's stated limitation describe these runs,
    so they belong to that machine's section. It is read from where the runs are filed
    (`data/results/<profile>/...`), not kept as a constant: a constant outlived the move of the
    publication from zen5-cpu to evo2 (#129).
    """
    owners = {pathlib.Path(d).parent.parent.name for d in arms.values()}  # <profile>/<suite>/<run>
    return next(iter(owners)) if len(owners) == 1 else None


def write_comparison(arms=None, control=None, suite=SUITE, profile=None):
    """Write one profile's four-way view under its measured revision.

    Returns (page or None, refusal or None). The pairing guard (gen_comparison.require_one_protocol)
    refuses two arms that were not measured under one protocol, and the recorder takes each arm's
    protocol identity from the commit its run started at -- so two arms of one suite recorded either
    side of a data commit differ in `harness.commit` alone. The guard compares the harness by the
    paths the binary is built from (`gen_comparison.harness_identity_same`), so those arms join;
    a change to the harness itself is still refused. The guard is the authority on whether the two
    arms are one session, so its refusal is not argued with here: the landing page publishes what
    stands on its own and says that the joined view is withheld, naming the field it disagrees on.
    """
    if arms is None:
        arms, control = current_arms()
    if 'mkl' not in arms or 'openblas' not in arms:
        return None, None
    profile = profile or publication_profile(arms)
    rev = load(arms['mkl'] / 'run.yaml')['library']['commit'][:12]
    out = ROOT / 'result' / (profile or '') / suite / f'{rev}-comparison.html'
    argv = ['--mkl', str(arms['mkl']), '--openblas', str(arms['openblas']), '--out', str(out)]
    if control is not None:
        argv += ['--control-mkl', str(control)]
    # The AOCL arm (AMD profiles, #95) is joined as a third arm when it has a current page. If the
    # guard refuses it, the MKL/OpenBLAS view is still written and the AOCL refusal is reported:
    # the third arm's disagreement says nothing about whether the first two are one session.
    if 'aocl' in arms:
        try:
            gen_comparison.main(argv + ['--aocl', str(arms['aocl'])])
            return out, None
        except gen_comparison.PairingRefused as refusal:
            print(f'the AOCL arm is not joined: {refusal}', file=sys.stderr)
    try:
        gen_comparison.main(argv)
    except gen_comparison.PairingRefused as refusal:
        # Only the pairing guard's own refusal is published around. Any other SystemExit from
        # gen_comparison (missing result files, an arm under the wrong column) still escapes and
        # fails the deploy, which is what a broken run must do.
        return None, str(refusal)
    return out, None


def write_comparisons(groups=None, history=None):
    """{profile: (page or None, refusal or None)}: one joined view per profile with two current arms.

    Every profile whose current `colmat-kernels` pages carry an MKL and an OpenBLAS arm gets its own
    view, filed under its own directory and paired with its own control arm (#114). A profile whose
    arms exist only in the history gets none: the join is a claim about one recording. A profile
    without both arms has nothing to join, and the landing page lists it as not measured.
    """
    if groups is None:
        current, history = current_cells()
        groups = publication_arms(current)
    elif history is None:
        # `control_arm` needs history anyway; collect it once here rather than once per profile.
        _, history = current_cells()
    out = {}
    for (profile, suite), arms in groups.items():
        if suite != SUITE or 'mkl' not in arms or 'openblas' not in arms:
            continue
        revision = load(arms['mkl'] / 'run.yaml')['library']['commit']
        out[profile] = write_comparison(arms, control_arm(profile, suite, revision, history),
                                       suite, profile)
    return out


def _min_verdict_ratio():
    """`timing.baseline.min_verdict_ratio`, the margin a below-baseline page applies (1.0 if none)."""
    return descriptor.current().timing_baseline.get('min_verdict_ratio') or 1.0


def _declared_orders(manifest):
    """The memory orders the recording's suite declares ('both orders', 'F order only', ...).

    The provenance block used to print "both orders" for every machine, because it was written for
    zen5's suite. `ohtaka-fat` declares `order: [f]`, so that sentence was false on its page.
    """
    path = ROOT / manifest['suite_file']
    suite = yaml.safe_load(path.read_text()) if manifest.get('suite_file') and path.exists() else {}
    orders = []
    for run in suite.get('runs') or []:
        for order in run.get('order') or []:
            if str(order).lower() not in orders:
                orders.append(str(order).lower())
    orders = orders or ['f', 'c']
    if set(orders) >= {'f', 'c'}:
        return 'both orders'
    names = {'f': 'F (column-major)', 'c': 'C (row-major)'}
    return ' and '.join(names.get(o, o.upper()) for o in orders) + ' order only'


def _observer_note(manifest):
    """The observer-unavailable caveat for `provenance_html`, or None when an observer was reserved."""
    threads = manifest.get('threads') or {}
    observer = threads.get('observer') or {}
    caveat = observer.get('caveat')
    if not caveat:
        return None
    affinity = html.escape(str(observer.get('affinity') or '-'))
    logical = (manifest.get('host') or {}).get('logical_cpus')
    cpu_sets = threads.get('cpu_sets') or {}
    sub_full = sorted(
        int(t) for t in (threads.get('counts') or [])
        if not (logical and str(t) in cpu_sets
                and len(set(family_matrix.parse_cpu_list(str(cpu_sets[str(t)])))) >= int(logical)))
    if sub_full:
        span = f'{sub_full[0]}T&ndash;{sub_full[-1]}T' if len(sub_full) > 1 else f'{sub_full[0]}T'
        detail = (f'; at {span} the observer is also unavailable for the whole invocation, '
                  'so the recorder shared a measured core (weaker guard evidence)')
    else:
        detail = '; the recorder shared a measured core (weaker guard evidence)'
    return (f'observer: <strong>unavailable</strong> ({html.escape(str(caveat))}), '
            f'recorder affinity <code>{affinity}</code>{detail}')


def _frequency_note(runs):
    """Frequency-evidence provenance items for `provenance_html`, always stated, never silent.

    The wording is `gen_comparison.frequency_item`'s, so the two generated pages cannot drift
    (#255 review n3), and there is one item per group of arms that share a record (#255 review n4):
    the arms are separate recordings, so the mkl arm's record is not the page's record when the
    openblas arm's differs.
    """
    arms = [{'label': vendor, 'manifest': manifest}
            for vendor, manifest in sorted(runs.items(), key=lambda kv: (kv[0] != 'mkl', kv[0]))]
    return [gen_comparison.frequency_item(labels, record)
            for labels, record in gen_comparison.frequency_records(arms)]


def commit_tags(commit, repo=None):
    """Tags naming `commit` in `extern/colmat` (or `repo`), or None when lookup cannot be made.

    Returns a sorted list of tag names (empty when `commit` is present in `repo` with no tag
    pointing at it) and `None` when `repo` is absent, not a git checkout, or cannot place `commit`
    -- so callers stay silent instead of asserting "no tag" without checking (#248).
    """
    if not commit:
        return None
    checkout = pathlib.Path(repo) if repo is not None else ROOT / 'extern' / 'colmat'
    if not checkout.exists():
        return None
    try:
        present = subprocess.run(
            ['git', '-C', str(checkout), 'cat-file', '-e', f'{commit}^{{commit}}'],
            capture_output=True,
        )
        if present.returncode != 0:
            return None
        out = subprocess.run(
            ['git', '-C', str(checkout), 'tag', '--points-at', str(commit)],
            capture_output=True, text=True,
        )
    except OSError:
        return None
    if out.returncode != 0:
        return None
    return sorted(line.strip() for line in out.stdout.splitlines() if line.strip())


def _select_tag(tags, version=None):
    """Pick the tag matching `version` when multiple tags point at one commit.

    A workspace release commit can carry one tag per crate (e.g. `v0.35.0` for `colmat` and
    `v0.26.0` for `colmat-traits` on `7b9ad9af`). Prefer the tag matching the declared `version`
    (`v<version>`, `<version>`, or `*-v<version>` / `*-<version>`); otherwise return the first tag.
    """
    if not tags:
        return None
    if version:
        v = str(version)
        for candidate in (f'v{v}', v):
            if candidate in tags:
                return candidate
        for tag in tags:
            if tag.endswith(f'-v{v}') or tag.endswith(f'-{v}'):
                return tag
    return tags[0]


def provenance_html(arms, folded=False, repo=None):
    """One profile's provenance section, read from its current arms' own manifests.

    It names its profile in its heading: it used to be one site-wide block on the landing page and
    read as if it described every machine (#116). On the landing page it sits folded inside the
    profile's card (`folded=True`); the chart pages, which are that profile's, show it open.

    Every value here is the recording's own: the measured library and its declared version, the
    upstream baseline, the harness and toolkit commits, the vendor builds and the kernel each one
    dispatched to. A restated constant goes stale silently -- this section restated the harness
    commit, the toolkit commit, the vendor kernel and the coverage of an earlier publication, and a
    reader had no way to tell that the page no longer described its own runs.
    """
    runs = {vendor: load(arm / 'run.yaml') for vendor, arm in arms.items()}
    if not runs:
        return ''
    first = runs.get('mkl') or next(iter(runs.values()))
    lib, up = first['library'], first['upstream']
    threads = '/'.join(str(t) for t in first['threads']['counts'])
    dtypes = ', '.join(first['run_spec']['dtypes'])
    orders = _declared_orders(first)
    items = [
        'recorded on <code>{host}</code> ({profile}), measured library <code>{url}</code> at '.format(
            host=html.escape(first['host']['hostname']), profile=html.escape(first['target_profile']),
            url=html.escape(lib['url']))
        + f"<code>{lib['commit']}</code>, declared version <code>{html.escape(str(lib.get('version')))}</code>, "
        + f"upstream <code>{up['commit']}</code> (<code>{html.escape(str(up.get('ref')))}</code>)",
        f"measurement toolkit <code>{first['toolkit']['commit']}</code>",
        # Each arm states the commit that recorded it: the runs of one publication can be recorded
        # at different commits (a data commit between them), and a single shared value would deny
        # what the page's own withheld-comparison note says.
        f"one row per engine: {'; '.join(_vendor_text(runs))}",
        f"the recorded suite's declared grid (<code>{html.escape(str(first.get('suite_id') or 'recorded suite'))}</code>): "
        f"{html.escape(dtypes)} at {threads}T, {html.escape(orders)}, every declared regime",
    ]
    obs_note = _observer_note(first)
    if obs_note:
        items.append(obs_note)
    items.extend(_frequency_note(runs))
    profile = html.escape(first['target_profile'])
    heading = f'Current {profile} recordings: scope and provenance'
    out = (f'<details>\n<summary>{heading}</summary>\n<ul>\n' if folded
           else f'<section>\n<h2>{heading}</h2>\n<ul>\n')
    out += ''.join(f'<li>{item}</li>\n' for item in items)
    out += '</ul>\n'
    if lib.get('tag'):
        tags = [str(lib['tag'])]
    else:
        tags = commit_tags(lib.get('commit'), repo=repo)
    if tags:
        tag = _select_tag(tags, lib.get('version'))
        tag_html = html.escape(tag)
        version_note = (f' (declared version <code>{html.escape(str(lib.get("version")))}</code>)'
                        if lib.get('version') else '')
        out += (f'<p><strong>Tag <code>{tag_html}</code> names this revision.</strong> '
                f"<code>{html.escape(lib['commit'][:12])}</code> carries tag "
                f'<code>{tag_html}</code>{version_note}.</p>\n')
    elif tags == []:
        out += ('<p><strong>No tag names this revision.</strong> '
                f"<code>{html.escape(lib['commit'][:12])}</code> is the library's development head, not a release: "
                f'the version string <code>{html.escape(str(lib.get("version")))}</code> comes from its '
                'manifest and does not identify this snapshot, and the published crates.io source for '
                'that version was cut from a different commit (see the worklog). The commit does '
                'identify it.</p>\n')
    openblas = runs.get('openblas')
    corename = (openblas or {}).get('vendor', {}).get('corename')
    if corename and not corename.lower().startswith('zen'):
        out += ('<p><strong>OpenBLAS arm: <code>' + html.escape(corename) + '</code> kernel, not '
                'Zen5-optimized.</strong> ' + html.escape(first['host']['cpu']) + ' dispatched to the '
                '<code>' + html.escape(corename) + '</code> kernel in the recorded run; comparisons with '
                'the MKL arm describe these builds and dispatched kernels, not a general vendor '
                'ranking on Zen5.</p>\n')
    return out + ('</details>' if folded else '</section>')


def _vendor_text(runs):
    """`MKL 2026.2 …` / `OpenBLAS 0.3.32 (dispatch Cooperlake) …` for each arm present."""
    out = []
    for vendor, run in runs.items():
        v = run['vendor']
        text = f"<code>{html.escape(str(v.get('name')))} {html.escape(str(v.get('version')))}</code>"
        if v.get('linkage'):
            text += f" ({html.escape(str(v['linkage']))})"
        if v.get('corename'):
            text += f", dispatch <code>{html.escape(str(v['corename']))}</code>"
        text += f", recorded by harness <code>{html.escape(str(run['harness']['commit']))}</code>"
        out.append(text)
    return out


def variant_label(variant):
    """`f64 / F order`: the name of one recorded dataset, as the nav and the index print it."""
    return f'{variant[0]} / {variant[1].upper()} order'


def machine_names(machines, unrecorded=()):
    """{profile: 'AMD Zen 5 · Ryzen AI MAX+ 395 · 16 cores'} from the data's own machines (#114).

    A chart page names the hardware it charts by what it is, not by the profile id alone: the id is
    a directory name, not a description (#116). The label is read from the recording (its host's
    CPU string, the architecture and core count `family_matrix` derives from it), so a new machine
    is named without a list to maintain here; a profile the data does not describe gets no label and
    the page falls back to the id.
    """
    names = {}
    for m in list(machines) + list(unrecorded):
        parts = [m['arch']] + ([m['model']] if m['model'] else []) \
            + ([f'{m["cores"]} cores'] if m['cores'] else [])
        names[m['profile']] = ' · '.join(p for p in parts if p)
    return names


def machine_text(profile, labels):
    """`AMD Zen 5 · … · 16 cores <code>evo2-zen5-16c</code>`, or the bare id when unknown."""
    name = labels.get(profile)
    if not name:
        return html.escape(profile)
    return f'{html.escape(name)} <code>{html.escape(profile)}</code>'


def machine_on(profile, labels):
    """`AMD Zen 5 · … · 16 cores (evo2-zen5-16c)`, or the bare id when unknown."""
    name = labels.get(profile)
    return f'{name} ({profile})' if name else profile


def machine_link(profile, labels, available):
    """The other machine in a chart page's nav, linked to that profile's first dataset page.

    A charted profile with no page for any declared dataset is named but not linked: the nav must
    not raise for it, and it must not send a reader to another machine's charts.
    """
    name = machine_text(profile, labels)
    if not available.get(profile):
        return name
    return f'<a href="{chart_page_name(profile, available[profile][0][0])}">{name}</a>'


def chart_page_name(profile, variant):
    """`throughput-<profile>-<dtype>-<order>.html`: one page per profile and dataset (#114).

    The pages sit at the site root rather than in a directory: the toolkit's frame links
    `index.html` and `history.html` beside them (`site.write_page`), and a nested path would
    break those links. The profile is in the name, so the page is the machine's own.
    """
    return f'throughput-{profile}-{variant[0]}-{variant[1]}.html'


def legacy_chart_page(variant):
    """`throughput-<dtype>-<order>.html`: the pre-#114 URL of a dataset's chart page."""
    return f'throughput-{variant[0]}-{variant[1]}.html'


def entry_profile(entry, site_root):
    """The profile a generated chart entry was drawn for, from the directory it was filed under."""
    base = pathlib.Path(site_root) / figures.OUT_DIR / 'throughput'
    return pathlib.Path(entry['svg']).relative_to(base).parts[0]


def write_throughput_pages(generated, arms_by_profile, site_root=None, labels=None):
    """One HTML page per recorded profile and declared (dtype, order) dataset of the charts (#114).

    The landing page links these instead of carrying every dataset's charts inline: a chart on
    it named no dataset, and the recorded c64 cells had no page at all. The charts used to be
    one set per variant for the one profile they were drawn from; a page per profile means a
    second machine's charts are its own, and a chart's page names the machine it describes.

    Each page opens with a one-line machine nav and a one-line dataset nav, then the charts of
    its own dataset; the profile's provenance, the suite's limitation, the chart notes and the
    revisions line follow below them (#106). The charts are the toolkit's
    (`figures.site_figures` wrote one set per profile and variant, from that variant's own
    cells), and so are the frame and the chart block (`site.write_page`, `figures.grid_html`),
    so no result page is duplicated here. The page and its machine nav name the hardware the
    charts describe (`machine_names`, from the data), with the profile id beside it (#114, #116).
    """
    site_root = pathlib.Path(site_root) if site_root else ROOT / 'result'
    labels = labels or {}
    config = yaml.safe_load((ROOT / 'benchmarks' / 'throughput.yaml').read_text())
    variants = [(v['dtype'], v['order']) for v in config['variants']]
    notes = markdown.markdown('\n'.join(f'- {line}' for line in config['page']['notes']))
    throughput = [f for f in generated if f['kind'] == 'throughput']
    profiles = list(dict.fromkeys(entry_profile(f, site_root) for f in throughput))
    # The datasets each profile actually has a chart page for: a profile that recorded one dtype
    # links only the pages it has.
    available = {profile: [(variant, [f for f in throughput if (f['dtype'], f['order']) == variant
                                     and entry_profile(f, site_root) == profile])
                           for variant in variants]
                 for profile in profiles}
    available = {p: [(v, e) for v, e in entries if e] for p, entries in available.items()}
    pages = {}
    for profile in profiles:
        machine_nav = ' &middot; '.join(
            f'<strong>{machine_text(other, labels)}</strong>' if other == profile else
            machine_link(other, labels, available)
            for other in profiles)
        provenance = provenance_html(arms_by_profile.get(profile) or {})
        provenance += f'<p><strong>Known limitation:</strong> {html.escape(limitation_text())}</p>\n'
        for variant, entries in available[profile]:
            # The runs behind the charts, as the toolkit states them (the same line each chart
            # set's README prints): a plotted number can come from the large-tier run, whose
            # revisions the daily provenance above does not name.
            revisions = markdown.markdown(entries[0]['revisions'])
            dataset_nav = ' &middot; '.join(
                f'<strong>{html.escape(variant_label(other))}</strong>' if other == variant else
                f'<a href="{chart_page_name(profile, other)}">{html.escape(variant_label(other))}</a>'
                for other, _ in available[profile])
            body = (f'<nav class="muted">machine: {machine_nav}</nav>\n'
                    f'<nav class="muted">dataset: {dataset_nav}</nav>\n'
                    + figures.grid_html(site_root, entries)
                    + f'\n{provenance}\n{notes}\n{revisions}\n')
            pages[(profile, variant)] = site.write_page(
                site_root, chart_page_name(profile, variant),
                f'Throughput charts: {variant_label(variant)} on {machine_on(profile, labels)}', body)
    return pages


def write_legacy_chart_pages(pages, publication=None, site_root=None, labels=None):
    """The pre-#114 flat URLs still resolve, to the profile's page of the same dataset.

    `result/throughput-<dtype>-<order>.html` was the page of that dataset for the one profile the
    charts were drawn from (the publication). It keeps its address and now redirects to that
    profile's page (or, without one, the first charted profile's): no published URL 404s, and a
    reader who bookmarked it lands on the same charts with the machine named.
    """
    site_root = pathlib.Path(site_root) if site_root else ROOT / 'result'
    labels = labels or {}
    targets = {}
    for (profile, variant), page in pages.items():
        if variant not in targets or profile == publication:
            targets[variant] = (profile, page)
    written = {}
    for variant, (profile, page) in targets.items():
        href = page.name
        # Without a publication profile (or without a page of that profile for this dataset) the
        # target is the first charted profile's, so the sentence names the page that is actually
        # linked instead of claiming it is the publication's.
        lead = ('These charts are one page per hardware profile now, and this dataset\'s page for '
                'the publication profile is:'
                if publication is not None and profile == publication else
                'These charts are one page per hardware profile now, and the page for this '
                'dataset is:')
        body = (f'<p class="muted">{lead}</p>\n'
                f'<p><a href="{html.escape(href)}">{html.escape(variant_label(variant))} on '
                f'{machine_text(profile, labels)} &rarr;</a></p>\n'
                f'<meta http-equiv="refresh" content="0; url={html.escape(href)}">\n')
        written[variant] = site.write_page(
            site_root, legacy_chart_page(variant),
            f'Throughput charts: {variant_label(variant)} (moved)', body)
    return written


def chart_nav_html(pages, profile):
    """One profile's dataset pages as one inline line, f64 / F (the default view) first."""
    return ' &middot; '.join(
        f'<a href="{page.name}">{html.escape(variant_label(variant))}</a>'
        + (' <span class="sm">(default view)</span>' if variant == ('f64', 'f') else '')
        for (owner, variant), page in pages.items() if owner == profile)


# The landing page's own styles, on top of the toolkit's frame (`site.CSS`), after the
# maintainer's mockup on #116. Win / tie / lose are carried by words and counts as well as by
# colour, and "not measured" is a white cell with a dashed border so it cannot read as a tie. The
# family matrix is a real `<table>` at every width: on a narrow screen it scrolls inside its box.
LANDING_CSS = """<style>
.sm{font-size:12px;color:#5f5e5a}
.topnav{display:flex;justify-content:space-between;flex-wrap:wrap;gap:.3rem 1rem;border-bottom:1px solid #dcdad3;padding-bottom:6px;margin-bottom:12px}
.headline{font-size:15px;margin:0 0 4px}
.tiles{display:grid;grid-template-columns:repeat(auto-fill,minmax(15rem,1fr));gap:12px}
.tile{border:1px solid #dcdad3;border-radius:12px;padding:12px 14px}
.tile .name{font-weight:600}
.big{font-size:26px;font-weight:500;margin-top:4px}
.big .unit{font-size:13px;color:#5f5e5a;font-weight:400}
.bar{display:flex;height:10px;border-radius:4px;overflow:hidden;margin:8px 0 6px;background:#f1efe8}
.bar .bw{background:#639922}.bar .bt{background:#b4b2a9}.bar .bl{background:#e24b4a}
.badge{padding:0 6px;border-radius:4px;font-size:12px;background:#faeeda;color:#633806;display:inline-block;max-width:100%}
.matrix-wrap{overflow-x:auto;margin:.4rem 0}
table.share{border-collapse:separate;border-spacing:4px;width:auto;min-width:100%}
table.share th,table.share td{border:0;padding:6px 8px;text-align:center;white-space:nowrap}
table.share th{background:none;font-weight:400;font-size:12px;color:#5f5e5a}
table.share th[scope=row]{text-align:left;position:sticky;left:0;background:#fff}
table.share td{border-radius:6px;font-size:13px}
table.share td a{color:inherit;text-decoration:none;display:block}
.w{background:#eaf3de;color:#27500a}.t{background:#f1efe8;color:#444441}.l{background:#fcebeb;color:#791f1f}
table.share td.na{background:#fff;border:1px dashed #c9c7bf;color:#888780;font-size:12px}
.lw{color:#27500a}.ll{color:#791f1f}
.placeholder{border:1px dashed #c9c7bf;border-radius:8px;padding:12px 14px}
.tabs{display:flex;flex-wrap:wrap;gap:6px;margin:0 0 14px}
.tabs a{border:1px solid #dcdad3;border-radius:8px;padding:4px 12px;text-decoration:none}
section.vendor{border-top:1px solid #dcdad3;padding-top:4px;margin-bottom:18px}
section.vendor:target,details.strictest:target{outline:2px solid #b4b2a9;outline-offset:6px;border-radius:4px}
.absent{border:1px dashed #c9c7bf;border-radius:8px;padding:8px 12px;margin:10px 0}
details.strictest{border-top:1px solid #dcdad3;padding:6px 0 12px}
details.strictest>summary{cursor:pointer;font-size:1.2em;font-weight:500}
details.machine{border-top:1px solid #dcdad3;padding:6px 0}
details.machine>summary{cursor:pointer;font-weight:500}
figure{margin:1rem 0 .3rem}figure img{max-width:100%}
</style>
"""


def suite_headlines(suites):
    """The capitalised caveats (`OS-SHARED, NOT COMPARABLE WITH THE 60T ROW: ...`) the suites'
    declarations lead their blind spots with, verbatim and in suite order: a caveat a recorded page
    shouts must not be dropped by the summary that links to it."""
    out = []
    for suite in suites:
        path = ROOT / 'benchmarks' / 'suites' / f'{suite}.yaml'
        if not path.exists():
            continue
        spots = (yaml.safe_load(path.read_text()).get('workloads') or {}).get('known_blind_spots') or []
        out += [spot for spot in spots if ':' in spot and spot.split(':', 1)[0].isupper()
                and spot not in out]
    return out


def _page_href(page):
    """A recorded page's HTML copy, relative to the site root (`result/`)."""
    return str(pathlib.PurePosixPath(page).relative_to('result').with_suffix('.html'))


def _vendors(labels):
    return ', '.join(family_matrix.VENDOR_LABELS.get(v, v) for v in labels)


def _short(machine):
    """`Zen 5 · 12 cores`: the matrix column heading."""
    arch = re.sub(r'^(AMD|Intel)\s+', '', machine['arch'])
    return f"{arch} · {machine['cores']} cores" if machine['cores'] else arch


def _families_text(machine, families):
    n = len([f for f in families if f in machine['families']])
    return f'{n} of {len(families)} families compared'


def headline_html(machines, families):
    """The generated headline: each claim carries its comparison set and its coverage, so no
    sentence is broader than the cells behind it."""
    def where(m, first):
        win = family_matrix.percentages(m['total'])[0]
        scope = f"vs {_vendors(m['compared'])}"
        if len([f for f in families if f in m['families']]) < len(families):
            scope += f', {_families_text(m, families)}'
        pct = f'<b>{win}%</b>' + (' of cells' if first else '')
        return pct, f'{html.escape(m["arch"])} ({html.escape(scope)})'

    decided = [m for m in machines if family_matrix.share(m['total'])]
    ahead = [m for m in decided if family_matrix.share(m['total'])[0] >= family_matrix.MOSTLY]
    behind = [m for m in decided if m not in ahead]
    sentences = []
    if ahead:
        parts = [f'{pct} on {name}' for pct, name in (where(m, i == 0) for i, m in enumerate(ahead))]
        joined = parts[0] if len(parts) == 1 else ', '.join(parts[:-1]) + ' and ' + parts[-1]
        sentences.append(f'colmat beats the fastest vendor library in {joined}.')
    for m in behind:
        pct, name = where(m, True)
        gaps = [f for f in families if f in m['families']
                and family_matrix.leaning(m['families'][f]) == 'lose']
        gap = ''
        if gaps:
            names = [f'<code>{html.escape(f)}</code>' for f in gaps]
            gap = '; ' + (names[0] if len(names) == 1 else ', '.join(names[:-1]) + ' and ' + names[-1]) \
                + (' is' if len(names) == 1 else ' are') + ' the gap'
        sentences.append(f'On {name}, colmat beats it in {pct}{gap}.')
    if not sentences:
        return '<p class="headline">No cell has been compared with a vendor library yet.</p>\n'
    return f'<p class="headline">{" ".join(sentences)}</p>\n'


def subline_html(revision, version):
    return (f'<p class="sm" style="margin:0 0 14px">Generated from the data. colmat '
            f'<code>{html.escape(revision)}</code> ({html.escape(str(version))}) &middot; F order, '
            f'{"/".join(family_matrix.DTYPES)}, every dimension &ge; {family_matrix.MIN_N} &middot; win or lose = a '
            'difference larger than the recorded spread (at least 5%), otherwise tie &middot; '
            '<a href="#method">how the numbers are made</a></p>\n')


def _why_uncounted(m, threads):
    """The reasons a machine's cells exist but none is counted, from the machine's own fields
    (`below_baseline`, `behind`, `threads`); empty when those fields name none."""
    why = []
    if m['below_baseline']:
        why.append('below the timing baseline')
    if m['behind']:
        why.append(f'recorded {m["behind"]} commits behind the pin')
    elif m['behind'] is None:
        why.append('recorded at a commit extern/colmat cannot place')
    if not threads:
        why.append('no counted thread row')
    return why


def tile_html(m, families, chart_href, anchor=None, opponent=None):
    """One machine's win-share tile. `m` is a machine (`family_matrix.machines`) or its view against
    one vendor (`vendor_view`); `anchor` is the tile's id, the profile unless given."""
    s = family_matrix.share(m['total'])
    t = m['total']
    lean = family_matrix.leaning(t)
    colour = {'win': 'lw', 'lose': 'll'}.get(lean, '')
    threads = m['threads']
    if opponent is None:
        # One arm: name it. "The fastest vendor arm" is a comparative with nothing to compare.
        arms = list(m.get('vendors') or m.get('compared') or [])
        opponent = (family_matrix.VENDOR_LABELS.get(arms[0], arms[0]) if len(arms) == 1
                    else 'the fastest vendor arm')
    thread_text = (f'{threads[0]}&ndash;{threads[-1]} threads' if len(threads) > 1
                   else f'{threads[0]} thread{"s" if threads[0] != 1 else ""}' if threads
                   else 'no counted thread row')
    # behind is None when extern/colmat cannot place the recorded commit: the badge then says the
    # distance is unknown and names the commit, rather than a count-free "older pin".
    pin = ('current pin' if m['behind'] == 0 else
           f'<span class="badge">older pin: {m["behind"]} commits behind</span>' if m['behind']
           else f'<span class="badge">older pin: <code>{html.escape(m["commit"][:7])}</code>, distance to the '
                'pin unknown (extern/colmat cannot place it)</span>')
    lines = []
    if s:
        win, tie, lose = family_matrix.percentages(t)
        lines.append(f'<div class="big {colour}">{win}% <span class="unit">win</span></div>')
        lines.append(f'<div class="bar" role="img" aria-label="win {win}%, tie {tie}%, '
                     f'lose {lose}%"><div class="bw" style="width:{100 * s[0]:.1f}%"></div>'
                     f'<div class="bt" style="width:{100 * s[1]:.1f}%"></div>'
                     f'<div class="bl" style="width:{100 * s[2]:.1f}%"></div></div>')
        lines.append(f'<div class="sm">{t["win"]} / {t["tie"]} / {t["lose"]} '
                     f'(win / tie / lose of {t["win"] + t["tie"] + t["lose"]} cells) &middot; vs '
                     f'{html.escape(_vendors(m["compared"]))}'
                     + (f' ({html.escape(_vendors(m["missing"]))} not measured)' if m['missing'] else '')
                     + (f' ({html.escape(_vendors(m["uncounted"]))} measured, no cell counted)'
                        if m.get('uncounted') else '')
                     + '</div>')
    else:
        why = _why_uncounted(m, threads)
        lines.append('<div class="big">&mdash;</div><div class="sm">cells recorded against '
                     f'{html.escape(opponent)}, none counted'
                     + (f': {html.escape("; ".join(why))}' if why else '') + '</div>')
    covered = _families_text(m, families)
    if len([f for f in families if f in m['families']]) < len(families):
        covered = f'<b>{covered}</b>'
    lines.append(f'<div class="sm">{covered} &middot; {thread_text} &middot; {html.escape(m["date"])} '
                 f'&middot; {pin}</div>')
    notes = []
    if m['provisional']:
        notes.append('<span class="badge" title="recorded on a development host">provisional</span>')
    if m['below_baseline']:
        margin = (f' (a verdict here also needs a ratio beyond {m["min_ratio"]:.2f}&times;)'
                  if m.get('min_ratio', 1.0) > 1 else '')
        notes.append('<span class="badge" title="the index marks these pages not comparable with the '
                     'timing baseline">below the timing baseline: '
                     f'{html.escape("; ".join(m["below_baseline"]))}{margin}</span>')
    if m['excluded']:
        excluded = sorted({t for a in m['excluded'] for t in a.manifest['threads']['counts']})
        notes.append(f'<span class="sm">{"/".join(map(str, excluded))}T os-shared run listed, not counted</span>')
    if m.get('os_shared'):
        notes.append(f'<span class="sm">{"/".join(map(str, m["os_shared"]))}T row measures every core '
                     '(no observing CPU left); listed, not counted</span>')
    for key, text in (('no_spread', 'without a recorded spread'),
                      ('unresolved', 'not evidence (a row\'s W as large as the difference)'),
                      ('withdrawn', 'withdrawn')):
        if t[key]:
            notes.append(f'<span class="sm">{t[key]} cells {text}, not counted</span>')
    if notes:
        lines.append(f'<div style="margin-top:4px">{" ".join(notes)}</div>')
    href = chart_href.get(m['profile'])
    link = (f'<a href="{html.escape(href)}">Throughput charts &rarr;</a>' if href
            else f'<a href="#runs-{html.escape(m["profile"])}">Recorded pages &rarr;</a>')
    simd = f' <span class="sm">({html.escape(m["simd"])})</span>' if m['simd'] else ''
    return (f'<div class="tile" id="{html.escape(anchor or m["profile"])}"><div class="name">{html.escape(m["arch"])}{simd}</div>'
            f'<div class="sm">{html.escape(m["model"])}'
            + (f' &middot; {m["cores"]} cores' if m['cores'] else '')
            + f' &middot; <code>{html.escape(m["profile"])}</code></div>'
            + ''.join(lines) + f'<div class="sm" style="margin-top:6px">{link}</div></div>\n')


def legend_html(unrecorded):
    """The tiles' legend and the declared machines with no recording yet."""
    out = ('<p class="sm" style="margin:8px 0 4px">Bar: <span class="lw">win</span> / tie / '
           '<span class="ll">lose</span>, as shares of the cells compared with that section\'s '
           'opponent on that machine. A machine recorded at an older pin is shown, not hidden, with a '
           'badge such as <span class="badge">older pin: N commits behind</span>.</p>\n')
    if unrecorded:
        names = ' &middot; '.join(
            f'{html.escape(u["arch"])}' + (f' ({html.escape(u["simd"])})' if u['simd'] else '')
            + f' &middot; {html.escape(u["model"])}' + (f' &middot; {u["cores"]} cores' if u['cores'] else '')
            + f' <code>{html.escape(u["profile"])}</code>' for u in unrecorded)
        out += f'<p class="sm" style="margin:0 0 18px">Not recorded yet: {names}.</p>\n'
    return out


def _vendor_anchor(vendor):
    return f'vs-{vendor}'


# The upstream baseline's section (#150): the opponent row and the words the section prints for it.
FAER_ANCHOR = 'vs-faer'
FAER_LABEL = 'upstream faer'


def faer_view(m):
    """`m` seen against the upstream baseline (#150): the machine, with `family_matrix.by_faer`'s
    families, counts, rule and recording in place of the fastest-of-all ones. Every field the tile
    prints about the recording is the machine's own arms' (`by_faer`), and the family rule is the
    faer one, so a family nobody recorded the faer row at is dashed on this matrix alone."""
    f = m['faer']
    fields = ('families', 'total', 'threads', 'os_shared', 'date', 'commit', 'behind', 'provisional',
              'below_baseline', 'min_ratio', 'in_rule')
    return dict(m, **{k: f[k] for k in fields}, compared=[family_matrix.FAER], missing=[],
                uncounted=[], excluded=[])


def vendor_view(m, vendor):
    """`m` seen against one vendor arm (#129): the same machine, with the families, the counts and
    the thread rows of `family_matrix.by_vendor` in place of the fastest-of-all ones. None when the
    machine has no arm of that vendor."""
    v = m['vendors'].get(vendor)
    if v is None:
        return None
    # Every field the tile prints about the recording is the vendor's arms' own (`by_vendor`): a
    # machine-level date, pin or thread range would describe another arm.
    fields = ('families', 'total', 'threads', 'os_shared', 'date', 'commit', 'behind', 'provisional',
              'below_baseline', 'min_ratio')
    return dict(m, **{k: v[k] for k in fields}, compared=[vendor], missing=[], uncounted=[],
                excluded=[a for a in m['excluded'] if a.vendor == vendor])


def vendor_headline_html(vendor, views, families):
    """`colmat beats MKL in 77% on Zen 5 · 12 cores, ... of the cells compared.`: one claim per
    machine that measured the arm, each carrying its coverage when it compared fewer families."""
    return opponent_headline_html(family_matrix.VENDOR_LABELS.get(vendor, vendor), views, families)


def opponent_headline_html(label, views, families):
    """The same one-line headline for any opponent: `label` names it ("MKL", "upstream faer")."""
    parts, undecided = [], []
    for m in views:
        s = family_matrix.percentages(m['total'])
        name = html.escape(_short(m))
        if not s:
            undecided.append(name)
            continue
        n = len([f for f in families if f in m['families']])
        scope = f' ({n} of {len(families)} families)' if n < len(families) else ''
        parts.append(f'<b>{s[0]}%</b> on {name}{html.escape(scope)}')
    sentences = []
    if parts:
        joined = parts[0] if len(parts) == 1 else ', '.join(parts[:-1]) + ' and ' + parts[-1]
        sentences.append(f'colmat beats {html.escape(label)} in {joined} of the cells compared.')
    if undecided:
        sentences.append(f'Measured against {html.escape(label)} but no cell counted on '
                         f'{", ".join(undecided)} (see the tile).')
    if not sentences:
        sentences.append(f'No machine measured {html.escape(label)}.')
    return f'<p class="headline">{" ".join(sentences)}</p>\n'


def vendor_section_html(vendor, machines, families, chart_href):
    """One vendor's section: headline, one tile per machine that measured the arm, the machines
    that did not ("not measured against X", no tile), and the family x machine matrix for the arm."""
    label = family_matrix.VENDOR_LABELS.get(vendor, vendor)
    opponent = f'the {label} arm'
    views = [v for v in (vendor_view(m, vendor) for m in machines) if v is not None]
    absent = [m for m in machines if m['profile'] not in {v['profile'] for v in views}]
    prefix = f'{vendor}-'
    out = (f'<section class="vendor" id="{_vendor_anchor(vendor)}">\n<h2>vs {html.escape(label)}</h2>\n'
           + vendor_headline_html(vendor, views, families))
    if views:
        out += ('<div class="tiles">\n'
                + ''.join(tile_html(v, families, chart_href, anchor=prefix + v['profile'], opponent=opponent)
                          for v in views)
                + '</div>\n')
    if absent:
        names = ' &middot; '.join(
            f'{html.escape(_short(m))} <code>{html.escape(m["profile"])}</code>'
            + (' <span class="sm">(an AMD-host arm; not an AMD CPU)</span>'
               if vendor in family_matrix.AMD_ONLY and not m.get('amd') else '')
            for m in absent)
        out += (f'<p class="absent sm">Not measured against {html.escape(label)}: {names}. '
                'No tile and no column: a machine that never ran the arm has no share against it.</p>\n')
    if views:
        out += matrix_html(views, families, chart_href, anchor=f'families-{vendor}', prefix=prefix,
                           opponent=opponent, heading=f'Win share by family vs {label}')
    return out + '</section>\n'


def faer_section_html(machines, families, chart_href):
    """The section the page opens with (#150): colmat against the upstream `faer` row.

    Same shape as a vendor's section -- headline, one tile per machine that recorded the row, the
    family x machine matrix -- with the `faer` row as the opponent and one cell per machine
    (`family_matrix.by_faer`), followed by the cells where colmat is slower than that row. A machine
    whose arms recorded no `faer` row gets no tile and is named here, like a vendor section names
    the machines that never ran its arm.
    """
    opponent = 'the upstream faer row'
    views = [faer_view(m) for m in machines if m['faer']['arms']]
    absent = [m for m in machines if not m['faer']['arms']]
    prefix = 'faer-'
    out = (f'<section class="vendor" id="{FAER_ANCHOR}">\n<h2>vs {html.escape(FAER_LABEL)}</h2>\n'
           + opponent_headline_html(FAER_LABEL, views, families)
           + '<p class="sm">The opponent is the <code>faer</code> row the recorded pages carry beside '
             'colmat -- upstream at <code>pins/upstream-faer.rev</code>, measured in the same binary '
             'as the colmat row -- judged by the same cell rule and the same verdict as the vendor '
             'sections. Each vendor arm is its own process with its own rows, so a cell is counted '
             'once per machine: where more than one arm recorded it, the arm in MKL, OpenBLAS, AOCL '
             'order stands for it.</p>\n')
    if views:
        out += ('<div class="tiles">\n'
                + ''.join(tile_html(v, families, chart_href, anchor=prefix + v['profile'],
                                    opponent=opponent) for v in views)
                + '</div>\n')
    if absent:
        names = ' &middot; '.join(
            f'{html.escape(_short(m))} <code>{html.escape(m["profile"])}</code>' for m in absent)
        out += (f'<p class="absent sm">Not compared with {html.escape(FAER_LABEL)}: {names}. No arm of '
                'that machine recorded a <code>faer</code> row beside a colmat row, so there is no '
                'tile and no column: its cells say nothing about colmat against upstream.</p>\n')
    if views:
        out += matrix_html(views, families, chart_href, anchor='families-faer', prefix=prefix,
                           opponent=opponent, row='faer',
                           heading=f'Win share by family vs {FAER_LABEL}')
    return out + regressions_html(machines) + '</section>\n'


def regressions_html(machines):
    """The cells colmat loses to the upstream baseline, largest ratio first (#150 item 5).

    The cell rule hides the small-n, C-order, multi-threaded regime where colmat is slower than
    upstream (tensor4all/colmat-rs#315), so the losses it does contain are the ones this page can
    state; each row links to the recorded page that carries its numbers.
    """
    cells = sorted(((m['profile'], c) for m in machines for c in m['regressions']),
                   key=lambda r: (-r[1]['ratio'], str(r[1]['at'])))
    head = ('<h3 id="faer-regressions">Where colmat is slower than upstream faer</h3>\n'
            '<p class="sm">Every cell above the verdict calls a loss against the <code>faer</code> '
            'row, largest first: the ratio is colmat\'s median over the faer median, so 1.20 means '
            'colmat took 20% longer on that cell. The cell rule hides the small-n, C-order, '
            'multi-threaded regime where colmat currently loses to upstream '
            '(tensor4all/colmat-rs#315); this is what the published cells show, and each row links '
            'to the recorded page it comes from.</p>\n')
    if not cells:
        return head + ('<div class="placeholder sm">No published cell inside the rule was recorded '
                       'as slower than upstream faer.</div>\n')
    rows = []
    for profile, cell in cells:
        family, shape, dtype, threads = cell['at']
        dims = ' &times; '.join(str(d) for d in shape if d)
        link = _page_href(cell['page'])
        suite = pathlib.PurePosixPath(cell['page']).parent.name
        rows.append(f'<tr><td><code>{html.escape(profile)}</code></td>'
                    f'<td>{html.escape(family)}</td>'
                    f'<td>{dims} &middot; {html.escape(dtype)} &middot; {threads}T</td>'
                    f'<td>{cell["colmat_ms"]:.3g}</td><td>{cell["opponent_ms"]:.3g}</td>'
                    f'<td><b>{cell["ratio"]:.2f}&times;</b></td>'
                    f'<td><a href="{html.escape(link)}">{html.escape(suite)}</a></td></tr>')
    return (head + '<div class="matrix-wrap"><table class="regressions">\n'
            '<thead><tr><th>machine</th><th>family</th><th>cell</th><th>colmat ms</th>'
            '<th>faer ms</th><th>colmat / faer</th><th>page</th></tr></thead>\n<tbody>\n'
            + '\n'.join(rows) + '\n</tbody></table></div>\n')


def tabs_html(vendors):
    """The tabs at the top: the faer section (#150), one anchor per vendor section, then the
    strictest view."""
    links = [f'<a href="#{FAER_ANCHOR}">vs {html.escape(FAER_LABEL)}</a>']
    links += [f'<a href="#{_vendor_anchor(v)}">vs {html.escape(family_matrix.VENDOR_LABELS.get(v, v))}</a>'
              for v in vendors]
    links.append('<a href="#vs-fastest">vs the fastest of all</a>')
    return f'<nav class="tabs" aria-label="opponent">{"".join(links)}</nav>\n'


def comparison_table_html(m, families):
    """One machine's per-family table: the win share against each vendor arm it measured beside the
    one against the fastest of all, so a reader sees how much of the gap is the per-cell minimum."""
    vendors = [v for v in family_matrix.VENDOR_ROWS if v in m['vendors']]
    if not vendors:
        return ''

    def cell(counts):
        if not counts:
            return '<td class="sm">&ndash;</td>'
        s = family_matrix.percentages(counts)
        if not s:
            return '<td class="sm">no decided cell</td>'
        tie = f' <span class="sm">({s[1]}% tie)</span>' if s[1] >= 50 else ''
        return (f'<td title="{counts["win"]} win / {counts["tie"]} tie / {counts["lose"]} lose">'
                f'{s[0]}%{tie}</td>')

    head = ''.join(f'<th>vs {html.escape(family_matrix.VENDOR_LABELS.get(v, v))}</th>' for v in vendors)
    rows = []
    for family in families:
        if family not in m['families'] and not any(family in m['vendors'][v]['families'] for v in vendors):
            continue
        rows.append(f'<tr><td>{html.escape(family)}</td>'
                    + ''.join(cell(m['vendors'][v]['families'].get(family)) for v in vendors)
                    + cell(m['families'].get(family)) + '</tr>')

    def whole(counts):
        s = family_matrix.percentages(counts)
        if not s:
            return '<td class="sm">no decided cell</td>'
        return f'<td><b>{s[0]}%</b> <span class="sm">({counts["win"]}/{counts["tie"]}/{counts["lose"]})</span></td>'
    rows.append('<tr><td><b>all cells</b></td>' + ''.join(whole(m['vendors'][v]['total']) for v in vendors)
                + whole(m['total']) + '</tr>')
    return (f'<p class="sm" style="margin:10px 0 2px"><b>{html.escape(_short(m))}</b> '
            f'<code>{html.escape(m["profile"])}</code></p>'
            f'<div class="matrix-wrap"><table class="vs-table" id="vs-table-{html.escape(m["profile"])}">'
            f'<tr><th>family</th>{head}<th>vs fastest of all</th></tr>'
            + ''.join(rows) + '</table></div>\n')


def strictest_html(machines, families, chart_href):
    """"vs the fastest of all", folded: the per-cell minimum over every vendor arm (#116's view)."""
    return ('<details class="strictest" id="vs-fastest">\n<summary>vs the fastest of all: the '
            'strictest view</summary>\n'
            '<p class="sm">Every cell compared with the vendor arm that was fastest at that cell, '
            'whichever library it was, inside that arm\'s own process. The cell rule and the verdict '
            'are the ones above; only the opponent differs. A machine with more arms faces a harder '
            'opponent here, so this view does not compare machines with each other.</p>\n'
            + headline_html(machines, families)
            + '<div class="tiles">\n' + ''.join(tile_html(m, families, chart_href) for m in machines)
            + '</div>\n'
            + '<h3 id="vs-tables">Per family: each vendor beside the fastest of all</h3>\n'
            + '<p class="sm">Win share of the decided cells (hover for win / tie / lose); the last '
              'row gives the counts. The difference between a vendor column and the last one is the '
              'part of the gap that comes from taking the per-cell minimum.</p>\n'
            + ''.join(comparison_table_html(m, families) for m in machines)
            + matrix_html(machines, families, chart_href, heading='Win share by family vs the fastest of all')
            + '</details>\n'
            # the tab lands on a folded section: open it when the anchor is followed
            + '<script>(function(){function o(){if(location.hash==="#vs-fastest"){'
              'var d=document.getElementById("vs-fastest");if(d)d.open=true;}}'
              'window.addEventListener("hashchange",o);o();})();</script>\n')


def _cell_href(m, family, chart_href):
    if m['profile'] in chart_href:
        return chart_href[m['profile']]
    pages = [c['page'] for c in m['families'][family]['cells']]
    return _page_href(pages[0]) if pages else f'#runs-{m["profile"]}'


def matrix_html(machines, families, chart_href, *, anchor='families', prefix='',
                opponent='the fastest vendor arm', heading='Win share by family', row='vendor'):
    """Win share by family: one row per family, one column per machine. The machines are either
    the machines (`opponent` the fastest arm) or their views against one opponent (`vendor_view`,
    `faer_view`), whose tiles carry `prefix` before the profile in their ids. `row` names the
    opponent's row in the dashed cells (`no vendor cell`, `no faer cell`); the view's own `in_rule`
    decides which families the section has a cell for."""
    head = ''.join(f'<th scope="col"><a href="#{html.escape(prefix + m["profile"])}">{html.escape(_short(m))}</a></th>'
                   for m in machines)
    words = {'win': ('w', 'mostly win'), 'lose': ('l', 'mostly lose'), 'tie': ('t', 'mostly tie'),
             'mixed': ('t', 'mixed')}
    rows = []
    for family in families:
        tds = []
        for m in machines:
            counts = m['families'].get(family)
            s = counts and family_matrix.percentages(counts)
            if counts is None:
                why = family_matrix.absence(m, family, row)
                word = why.split(' (', 1)[0]
                tds.append(f'<td class="na" title="{html.escape(why)}">{html.escape(word)}</td>')
                continue
            if not s:
                tds.append(f'<td class="na" title="{counts["no_spread"]} without a recorded spread, '
                           f'{counts["unresolved"]} unresolved, {counts["withdrawn"]} withdrawn">no decided cell</td>')
                continue
            cls, word = words[family_matrix.leaning(counts)]
            title = (f"{counts['win']} win / {counts['tie']} tie / {counts['lose']} lose of "
                     f"{counts['win'] + counts['tie'] + counts['lose']} cells against {opponent}")
            tds.append(f'<td class="{cls}"><a href="{html.escape(_cell_href(m, family, chart_href))}" '
                       f'title="{html.escape(title)}">{s[0]}% &middot; {word}</a></td>')
        rows.append(f'<tr><th scope="row">{html.escape(family)}</th>{"".join(tds)}</tr>')
    return (f'<h3 id="{html.escape(anchor)}">{html.escape(heading)}</h3>\n'
            '<div class="matrix-wrap"><table class="share">\n'
            f'<thead><tr><th></th>{head}</tr></thead>\n<tbody>\n{chr(10).join(rows)}\n</tbody></table></div>\n'
            '<p class="sm" style="margin:6px 0 18px">Each cell is the share of that family\'s cells '
            f'colmat wins against {html.escape(opponent)}, and links to that machine\'s throughput charts '
            '(or, where it has none yet, the recorded page). Cell colour: mostly win / mixed or tie / '
            'mostly lose, where "mostly" is more than half of the cells; the word says the same. '
            f'"Not measured" (the machine recorded no row of the family), "no {html.escape(row)} cell" (rows '
            'recorded, none with a row of that opponent inside the cell rule) and "no decided cell" are white '
            'cells with a dashed border and are never coloured as a tie. Hover '
            'for the counts.</p>\n')


def _line_name(key):
    profile, vendor = key
    return f'{profile} · vs {family_matrix.VENDOR_LABELS.get(vendor, vendor)}'


def across_pins_html(points, machines):
    """Win share across pins: one line per (machine, vendor) (#129), from the second pin that line
    has a share at. `points` is `family_matrix.across_pins`, keyed by (profile, vendor)."""
    # A pin without a decided cell has no share (`counts` None, `why` set): it is never plotted,
    # never tabled and never counted as a pin with a share, whatever the producer handed over.
    def has_share(p):
        return p['counts'] is not None and family_matrix.share(p['counts']) is not None
    profiles = [m['profile'] for m in machines]
    keys = sorted((k for k in points if k[0] in profiles),
                  key=lambda k: (profiles.index(k[0]), family_matrix.vendor_rank(k[1])))
    lines = {k: [p for p in points[k] if has_share(p)] for k in keys}
    drawn = {k: v for k, v in lines.items() if len(v) >= 2}
    out = '<h2 id="pins">Win share across pins</h2>\n'
    if not drawn:
        why = []
        for k in keys:
            skipped = [p for p in points[k] if not has_share(p)]
            n = len(lines[k])
            text = (f'<code>{html.escape(_line_name(k))}</code>: '
                    + (f'{n} pin{"s" if n != 1 else ""} with a share' if n else 'no pin with a share'))
            if skipped:
                reasons = sorted({p['why'] or 'no decided cell' for p in skipped})
                text += f', {len(skipped)} pin(s) without one ({html.escape("; ".join(reasons))})'
            why.append(text)
        return out + ('<div class="placeholder sm">One line per machine and vendor arm, appearing from '
                      'the second pin with a share. Not yet: ' + '; '.join(why) + '.</div>\n')
    width, height, pad = 640, 220, 36
    every = sorted({p['date'] for v in drawn.values() for p in v})
    x = {d: pad + (width - 2 * pad) * (i / max(1, len(every) - 1)) for i, d in enumerate(every)}
    y = lambda share: height - pad - (height - 2 * pad) * share   # noqa: E731
    palette = ('#185fa5', '#639922', '#e24b4a', '#7f4fb5', '#b4801d')
    # colour = machine, dash = vendor, and the end label names both
    dashes = {'mkl': '', 'openblas': '6 3', 'aocl': '2 3'}
    colours = {p: palette[i % len(palette)] for i, p in enumerate(dict.fromkeys(k[0] for k in drawn))}
    svg = [f'<svg viewBox="0 0 {width} {height}" width="100%" role="img" aria-label="win share across pins">',
           f'<text x="{pad}" y="14" font-size="11" fill="#5f5e5a">win share (% of cells), linear</text>']
    for level in (0, .5, 1):
        svg.append(f'<line x1="{pad}" x2="{width - pad}" y1="{y(level):.1f}" y2="{y(level):.1f}" stroke="#dcdad3"/>'
                   f'<text x="4" y="{y(level) + 4:.1f}" font-size="11" fill="#5f5e5a">{round(level * 100)}%</text>')
    table = []
    for key, pts in drawn.items():
        colour, dash = colours[key[0]], dashes.get(key[1], '4 2')
        coords = ' '.join(f'{x[p["date"]]:.1f},{y(family_matrix.share(p["counts"])[0]):.1f}' for p in pts)
        svg.append(f'<polyline fill="none" stroke="{colour}" stroke-width="2"'
                   + (f' stroke-dasharray="{dash}"' if dash else '') + f' points="{coords}"/>')
        svg.append(f'<text x="{width - pad + 4}" y="{y(family_matrix.share(pts[-1]["counts"])[0]) + 4:.1f}" '
                   f'font-size="11" fill="{colour}">{html.escape(_line_name(key))}</text>')
        for p in pts:
            s = family_matrix.percentages(p['counts'])
            n = p['counts']['win'] + p['counts']['tie'] + p['counts']['lose']
            table.append(f'<tr><td>{html.escape(key[0])}</td>'
                         f'<td>{html.escape(family_matrix.VENDOR_LABELS.get(key[1], key[1]))}</td>'
                         f'<td><code>{html.escape(p["commit"][:12])}</code></td>'
                         f'<td>{html.escape(p["date"])}</td><td>{s[0]}%</td><td>{s[1]}%</td>'
                         f'<td>{s[2]}%</td><td>{n}</td><td>{html.escape(", ".join(p.get("suites", [])))}</td></tr>')
    svg.append('</svg>')
    return (out + ''.join(svg)
            + '<p class="sm">x: the pins in recording order; y: win share against one vendor arm, '
              '0&ndash;100%; colour is the machine, dash the vendor (solid MKL, dashed OpenBLAS, dotted '
              'AOCL). Each point is over the decided cells of that pin\'s own pages of that arm (one '
              'per suite), so two points can be over different cell sets: the table gives each '
              'point\'s cells and suites.</p>\n'
            + '<details><summary class="sm">table: the plotted numbers</summary><table>'
            + '<tr><th>machine</th><th>vs</th><th>colmat</th><th>recorded</th><th>win</th><th>tie</th>'
            '<th>lose</th><th>decided cells</th><th>suites</th></tr>'
            + ''.join(table) + '</table></details>\n')


def trend_html(trend):
    """The representative cases across pins, each with its scale stated and its numbers as a table."""
    if not trend:
        return ''
    root = ROOT / 'result'
    items = []
    for f in trend:
        svg = f['svg'].relative_to(root).as_posix()
        text = f['data'].read_text()
        table = markdown.markdown(text.split('\n', 1)[1] if text.startswith('# ') else text,
                                  extensions=['tables'])
        items.append(
            f'<figure><a href="{html.escape(svg)}"><img src="{html.escape(svg)}" '
            f'alt="{html.escape(f["title"])}"></a>'
            f'<figcaption><strong>{html.escape(f["title"])}</strong>: median time per pin in ms '
            '(lower is faster), log axis (the minor gridlines are the values between the labelled '
            'ticks), the bar is the between-start spread; the panels share their pin axis side by '
            'side.</figcaption></figure>\n'
            f'<details><summary class="sm">table: the plotted numbers</summary><div class="matrix-wrap">{table}'
            f'</div><p class="sm"><a href="{html.escape(f["data"].relative_to(root).as_posix())}">'
            'as Markdown</a></p></details>\n')
    # The trend joins a column only within one profile and power state, so it carries the earlier
    # machine's pins beside the current one's; naming a single machine here would mislabel them.
    return ('<details><summary>Representative cases across pins (time; one line per machine and '
            'power state)</summary>\n'
            + ''.join(items) + '</details>\n')


def method_html(machines):
    """How the numbers are made: the scripts, the inputs, the pins, the rule, the noise floor."""
    toolkit = re.search(r'campaign-toolkit@([0-9a-f]{40})', (ROOT / 'requirements.txt').read_text())
    pins = {name: rev_file_value((ROOT / 'pins' / name).read_text())
            for name in ('colmat.rev', 'upstream-faer.rev')}
    floors, worst = [], 0.0
    for m in machines:
        medians = [g['between_median'] for g in (report_run.spread_guide(a.best, a.within) for a in m['arms'])
                   if g['between_median'] is not None]
        if medians:
            floors.append(f'{html.escape(m["profile"])} {statistics.median(medians):.2%}')
            worst = max(worst, statistics.median(medians))
    caveats = ''.join(f'<li><code>{html.escape(m["profile"])}</code>: {html.escape(h)}</li>'
                      for m in machines
                      for h in suite_headlines(sorted({a.suite for a in m['arms'] + m['excluded']})))
    pages = sum(len(m['arms']) + len(m['excluded']) for m in machines)
    return (
        '<h2 id="method">How the numbers are made</h2>\n<ul>\n'
        '<li>Generated on every Pages deploy by <code>scripts/gen_site.py</code>; every share comes from '
        '<code>scripts/family_matrix.py</code> (<code>python3 scripts/family_matrix.py</code> prints the '
        'same counts and the same percentages, rounded by the same function), which the cross-host vendor-loss table (#108) is meant to read too. No timing runs '
        'here.</li>\n'
        f'<li>Inputs: the <code>run.yaml</code> and the CSVs it names of the {pages} current pages '
        '(<code>result/INDEX.md</code>, the index\'s own rule), under <code>data/results/</code>.</li>\n'
        f'<li>A cell: one family, shape, dtype and thread count, F order, {"/".join(family_matrix.DTYPES)}, '
        f'every dimension &ge; {family_matrix.MIN_N}, batch 1, the kernel route (the '
        '<code>api-inclusive</code> rows are not counted). In the faer section colmat is compared with '
        'the upstream <code>faer</code> row of the same run, one cell per machine (where several vendor '
        'arms recorded a cell, the arm in MKL, OpenBLAS, AOCL order stands for it); in a vendor\'s '
        'section, with that vendor\'s row, inside that arm\'s own process; in the folded strictest '
        'view, with the vendor row of the fastest vendor arm for that cell. The grouping is the only '
        'difference (<code>family_matrix.by_vendor</code> and <code>by_faer</code> call '
        '<code>tally</code> with one vendor\'s arms, or with the faer row as the opponent).</li>\n'
        '<li>Win / tie / lose: each recorded value is the median of the process medians, and '
        '<code>&plusmn;</code> the sample SD of those medians across process starts. A win or a loss '
        'is a difference larger than the two rows\' combined relative SD, floored at 5%, and larger '
        'than each row\'s printed <code>&plusmn;</code> '
        '(<code>campaign_toolkit.report_run.comparison_verdict</code>, the rule behind every recorded '
        'page\'s <code>vs</code> column); inside that band it is a tie. A cell without two process sets '
        'has no spread and is not counted; neither is a vendor row a pre-fair harness recorded '
        '(<code>gen_comparison.fair_harness</code>). An arm a machine never ran is "not measured", never a '
        'share.</li>\n'
        f'<li>Toolkit: <code>campaign-toolkit</code> at <code>{toolkit.group(1) if toolkit else "?"}</code> '
        '(<code>requirements.txt</code>).</li>\n'
        f'<li>Libraries: <code>extern/</code> materialised at the pins by '
        f'<code>scripts/setup_extern_deps.sh</code>: colmat <code>{html.escape(pins["colmat.rev"])}</code> '
        f'(<code>pins/colmat.rev</code>), faer <code>{html.escape(pins["upstream-faer.rev"])}</code> '
        '(<code>pins/upstream-faer.rev</code>).</li>\n'
        + (f'<li>Noise floor: the median between-start range of a row is {"; ".join(floors)} (the runs\' '
           'own spread guides)'
           + ('; the 5% floor is above all of them' if worst < report_run.VERDICT_FLOOR
              else '; above 5% on at least one machine, where the band is wider than 5%')
           + '.</li>\n' if floors else '')
        + '<li>An <code>os-shared</code> run measures every core, leaving none to the observing side; it '
          'is listed under its machine and never counted in a share. A thread row whose declared CPU '
          'set covers every logical CPU of the host is the same case inside a normal profile: it is '
          'named on the machine\'s tile and never counted.</li>\n'
        + '<li>A page marked <em>below the timing baseline</em> was recorded with less priming or fewer '
          'repetitions than the campaign froze, so a few-percent difference on it may be the bias, not '
          'the library: a verdict there also requires a ratio beyond '
          f'<code>timing.baseline.min_verdict_ratio</code> ({_min_verdict_ratio():.2f}&times;), the same '
          'margin the page\'s own header states.</li>\n'
        + (f'<li>Caveats the suites declare:<ul>{caveats}</ul></li>\n' if caveats else '')
        + '</ul>\n')


def _arm_label(arm):
    vendor = arm.manifest.get('vendor') or {}
    name = family_matrix.VENDOR_LABELS.get(arm.vendor, arm.vendor)
    return f"{name} {vendor['version']}" if vendor.get('version') else name


def machine_html(m, *, chart_nav, comparison, notices, unpinned):
    """One machine's folded provenance: its arms, run pages, caveats and recorded provenance."""
    arms = [label for _, label in sorted({(family_matrix.vendor_rank(a.vendor), _arm_label(a))
                                          for a in m['arms']})]
    pages = []
    for arm in sorted(m['arms'] + m['excluded'], key=lambda a: (a.profile, a.suite, family_matrix.vendor_rank(a.vendor))):
        extra = '' if arm.coverage in (None, 'full') else f' <span class="sm">({html.escape(arm.coverage)})</span>'
        if arm in m['excluded']:
            extra += ' <span class="sm">(os-shared, not counted)</span>'
        pages.append(f'<li><a href="{html.escape(_page_href(arm.page))}">{html.escape(arm.suite)} &middot; '
                     f'{html.escape(family_matrix.VENDOR_LABELS.get(arm.vendor, arm.vendor))}</a>{extra}</li>')
    links = []
    if chart_nav:
        links.append(f'<li>charts: {chart_nav}</li>')
    if comparison:
        links.append(f'<li>{comparison}</li>')
    headlines = suite_headlines(sorted({a.suite for a in m['arms'] + m['excluded']}))
    return (
        f'<details class="machine" id="runs-{html.escape(m["profile"])}"><summary>'
        f'{html.escape(m["arch"])} &middot; {html.escape(m["model"])} &middot; <code>{html.escape(m["profile"])}</code>'
        '</summary>\n'
        + ('<p class="summary"><strong>Unpinned profile</strong>: not comparable with the pinned '
           'profiles.</p>\n' if unpinned else '')
        + f'<p class="sm">recorded {html.escape(m["date"])} at colmat <code>{html.escape(m["commit"][:12])}</code>'
          f' &middot; vendor arms: {html.escape(", ".join(arms))}</p>\n'
        + ''.join(f'<p class="summary">{html.escape(h)}</p>\n' for h in headlines)
        + (f'<ul>{"".join(links)}</ul>\n' if links else '')
        + f'<p class="sm">recorded pages:</p>\n<ul>{"".join(pages)}</ul>\n'
        + ''.join(notices)
        + '</details>\n')


def main(argv=None):
    ap = argparse.ArgumentParser()
    ap.add_argument('--repo-ref', default='main', help='the branch the site is published from')
    args = ap.parse_args(argv)
    descriptor.set_root(ROOT)
    problems = pin_recorded.campaign_problems()
    if problems:
        for problem in problems:
            print(f'FAIL {problem}', file=sys.stderr)
        print('FAIL the site is not written while the pin has no current recording', file=sys.stderr)
        return 1
    index = ROOT / 'result' / 'index.html'
    current, history = current_cells()
    groups = publication_arms(current)
    # The same collection's history is the control arms' source, so it is not collected again.
    comparisons = write_comparisons(groups, history)
    # One joined view per profile, drawn from that profile's own runs (#114); the landing page
    # links each machine to its own.
    # The publication is the profile with the current `colmat-kernels` pages: its charts are what the
    # pre-#114 dataset URLs showed, so those URLs keep resolving to them. With more than one such
    # profile it is the first in the index's declaration order; that is the redirect target below.
    published = next((profile for (profile, suite) in groups if suite == SUITE), None)
    # The charts are generated once (from the runs behind the current pages, the same rule
    # `site.write_site` applies): the throughput ones onto one page per profile and (dtype, order)
    # dataset, the trend ones onto the landing page.
    view = site.campaign_view(ROOT, index.parent)
    current = [ROOT / c['page']['page'] for c in view['current'] if c['page']]
    generated = figures.site_figures(ROOT, index.parent, current)
    # The provenance each chart page prints: the profile's own current arms, merged with the daily
    # suite last so a vendor recorded under both suites keeps the daily run's grid and threads (as
    # it was before #114).
    chart_arms = {}
    for (profile, suite), arms in sorted(groups.items(), key=lambda kv: kv[0][1] == SUITE):
        chart_arms[profile] = dict(chart_arms.get(profile) or {}, **arms)
    order, pages, history = family_matrix.collect()
    machines = family_matrix.machines(order, pages)
    unrecorded = family_matrix.unrecorded(order, pages)
    labels = machine_names(machines, unrecorded)
    chart_pages = write_throughput_pages(generated, chart_arms, labels=labels)
    write_legacy_chart_pages(chart_pages, published, labels=labels)
    trend = [f for f in generated if f['kind'] != 'throughput']
    # The toolkit writes the history and the HTML copy of every recorded page; the landing page
    # it writes is then replaced by the summary below, in the same frame (`site.write_page`).
    site.write_site(index.parent, pins=[PIN], repo_ref=args.repo_ref, title='colmat benchmark',
                    root=ROOT, charts=trend)

    families = family_matrix.universe(machines)
    # One section per vendor arm the campaign declares, in MKL, OpenBLAS, AOCL order (#129).
    features = descriptor.current().measured.get('features') or list(family_matrix.VENDOR_ROWS)
    vendors = sorted({v for v in features if v in family_matrix.VENDOR_ROWS}
                     | {v for m in machines for v in m['vendors']}, key=family_matrix.vendor_rank)
    # Every profile the charts were drawn for links to its own pages (#114): the charted profiles
    # are the ones `figures.site_figures` wrote a set for, not the publication alone.
    charted = list(dict.fromkeys(profile for profile, _variant in chart_pages))
    chart_href = {profile: next(page.name for (owner, _variant), page in chart_pages.items()
                                if owner == profile)
                  for profile in charted}
    first_chart = next((page.name for (profile, _variant), page in chart_pages.items()
                        if profile == published),
                       next((page.name for page in chart_pages.values()), '#families'))

    provenance = []
    for m in machines:
        notices, comparison_link = [], None
        joined, refusal = comparisons.get(m['profile'], (None, None))
        if joined is not None:
            n_cells = len(re.findall(r'<tr><td class="k">', joined.read_text()))
            comparison_link = (f'<a href="{joined.relative_to(index.parent)}">joined comparison</a>'
                               f' <span class="sm">(colmat, faer and every vendor arm in one table, '
                               f'{n_cells} cells)</span>')
        if refusal is not None:
            notices.append('<p><strong>The joined comparison is withheld:</strong> the vendor arms '
                           'of this recording were not accepted as one session. The pairing guard '
                           f'reported:</p>\n<pre>{html.escape(refusal)}</pre>\n')
        own = chart_arms.get(m['profile'])
        if own:
            text = provenance_html(own, folded=True)
            if (m['profile'], SUITE) in groups:
                text = text.replace('</ul>\n', '</ul>\n<p><strong>Known limitation:</strong> '
                                    + html.escape(limitation_text()) + '</p>\n', 1)
            notices.append(text)
        else:
            first_suite = m['arms'][0].suite
            notices.append(provenance_html({a.vendor: a.run_dir for a in m['arms'] if a.suite == first_suite},
                                           folded=True))
        provenance.append(machine_html(
            m, chart_nav=chart_nav_html(chart_pages, m['profile']) if m['profile'] in chart_href else '',
            comparison=comparison_link, notices=notices, unpinned=m['profile'] in view['unpinned']))

    newest = max((a for m in machines for a in m['arms']), key=lambda a: a.date, default=None)
    revision = newest.commit[:7] if newest else ''
    version = newest.manifest['library'].get('version') if newest else ''
    body = (
        LANDING_CSS
        + '<nav class="topnav sm"><span><a href="#overview">Overview</a> &middot; '
          f'<a href="{html.escape(first_chart)}">Throughput</a> &middot; <a href="#runs">Runs</a> &middot; '
          '<a href="history.html">History</a> &middot; <a href="#method">How the numbers are made</a></span></nav>\n'
        + '<section id="overview">\n'
        + subline_html(revision, version)
        + tabs_html(vendors)
        + faer_section_html(machines, families, chart_href)
        + ''.join(vendor_section_html(v, machines, families, chart_href) for v in vendors)
        + legend_html(unrecorded)
        + strictest_html(machines, families, chart_href)
        + '</section>\n'
        + across_pins_html(family_matrix.across_pins(history, machines), machines)
        + trend_html(trend)
        + method_html(machines)
        + '<h2 id="runs">Provenance and run pages, per machine</h2>\n'
        + ''.join(provenance)
        + (f'<p><a href="history.html">History of published records</a> '
           f'<span class="sm">({len(view["history"])} older page(s))</span></p>\n'))
    site.write_page(index.parent, 'index.html', 'colmat benchmark', body)
    print(f'wrote {index} ({len(machines)} machine(s) x {len(families)} families)')
    return 0


if __name__ == '__main__':
    sys.exit(main())
