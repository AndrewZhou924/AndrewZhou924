/** Rebuild the editable Alpha diagram and its responsive README exports.
 * Set RUNTIME_NODE_MODULES and PRESENTATIONS_SKILL_DIR to the bundled runtime,
 * then run: node scripts/build_alpha_diagram.mjs /path/to/private-build-directory
 * Review output/ before copying the generated files into assets/.
 */
import fs from 'node:fs/promises';
import path from 'node:path';
import {createRequire} from 'node:module';
import {fileURLToPath, pathToFileURL} from 'node:url';

const require = createRequire(import.meta.url);
const {Presentation, PresentationFile} = await import(pathToFileURL(require.resolve(
  '@oai/artifact-tool', {paths: [process.env.RUNTIME_NODE_MODULES || process.cwd()]},
)).href);
const skillDir = process.env.PRESENTATIONS_SKILL_DIR;
if (!skillDir || !process.argv[2]) throw new Error('Set PRESENTATIONS_SKILL_DIR and provide a build directory.');
const {resolvePresentationFont, makeSpeakerNotesParagraphs, finalizePresentation} = await import(
  pathToFileURL(path.join(skillDir, 'container_tools/artifact_tool_utils.mjs')).href,
);
const {defineLayoutSlot, fillLayoutSlot} = await import(
  pathToFileURL(path.join(skillDir, 'container_tools/native_layout_slots.mjs')).href,
);
const assets = path.resolve(path.dirname(fileURLToPath(import.meta.url)), '../assets');
const work = path.resolve(process.argv[2]);
await fs.mkdir(path.join(work, 'build'), {recursive: true});
await fs.mkdir(path.join(work, 'output'), {recursive: true});
const font = resolvePresentationFont({fontFamily: 'Avenir Next'});
const noLine = {style: 'solid', fill: 'none', width: 0};
const systems = [
  {key: 'alphaapollo', name: 'AlphaApollo', verb: 'Reason', input: 'Task, domain & budget', output: 'Results, traces & artifacts'},
  {key: 'alphadiana', name: 'AlphaDiana', verb: 'Measure', input: 'Model × harness × benchmark', output: 'Scores, diagnoses & cost'},
  {key: 'alphahebe', name: 'AlphaHebe', verb: 'Improve', input: 'Feedback + optimization budget', output: 'Versioned updates'},
];
const sourceNotes = [
  'AlphaApollo execution architecture and recording: https://alphaapollo.org/#architecture (checked 2026-12-06).',
  'AlphaDiana measurement scope and component comparisons: https://alphadiana.org/ (checked 2026-12-06).',
  'AlphaHebe optimization targets, training methods, budgeted selection, and version history: https://github.com/tmlr-group/AlphaHebe (checked 2026-12-06).',
  'Official original logos: https://alphaapollo.org/img/brand/red-a-logo.svg ; https://alphadiana.org/img/brand/blue-arrow-logo.svg ; https://alphahebe.org/img/brand/green-h-logo.svg',
];
function palette(dark) {
  return dark
    ? {bg: '#13242C', panel: '#192E36', inset: '#203941', ink: '#E5EEEB', muted: '#A1B5B6', line: '#38535C', colors: ['#E8A0A6', '#8DBBDC', '#93C9B0']}
    : {bg: '#F7F9F7', panel: '#FFFFFF', inset: '#EDF3EF', ink: '#243C40', muted: '#647C7B', line: '#D4E0D8', colors: ['#A45662', '#467A9F', '#3F8064']};
}
function style(size, color, alignment = 'left', bold = false) {
  return {typeface: font, fontSize: `${size}pt`, color, bold, alignment, verticalAlignment: 'top', insets: 0, wrap: 'none'};
}
function text(slide, name, value, x, y, w, h, size, color, alignment = 'left', bold = false) {
  const s = slide.shapes.add({name, geometry: 'textbox', position: {left: x, top: y, width: w, height: h}, fill: 'none', line: noLine});
  s.text = value;
  s.text.style = style(size, color, alignment, bold);
  return s;
}
function box(slide, name, x, y, w, h, fill, stroke) {
  return slide.shapes.add({name, geometry: 'roundRect', position: {left: x, top: y, width: w, height: h},
    fill, line: stroke ? {style: 'solid', fill: stroke, width: 1.2} : noLine, adjustmentList: [{name: 'adj', formula: 'val 4500'}]});
}
// Paths and arrowheads remain editable native shapes, including return routes.
function route(slide, name, points, color, arrow = false, width = 1.8) {
  const xs = points.map(p => p[0]), ys = points.map(p => p[1]);
  const left = Math.min(...xs), top = Math.min(...ys);
  const w = Math.max(1, Math.max(...xs) - left), h = Math.max(1, Math.max(...ys) - top);
  slide.shapes.add({name, geometry: 'custom', position: {left, top, width: w, height: h}, fill: 'none', line: {style: 'solid', fill: color, width},
    customPaths: [{width: w, height: h, commands: points.map(([x, y], i) => ({[i ? 'lineTo' : 'moveTo']: {x: x - left, y: y - top}}))}]});
  if (!arrow) return;
  const [ex, ey] = points.at(-1), [px, py] = points.at(-2);
  const angle = Math.atan2(ey - py, ex - px), len = 8, spread = 4;
  const vertices = [[ex, ey], [ex - len * Math.cos(angle) + spread * Math.sin(angle), ey - len * Math.sin(angle) - spread * Math.cos(angle)], [ex - len * Math.cos(angle) - spread * Math.sin(angle), ey - len * Math.sin(angle) + spread * Math.cos(angle)]];
  const ax = Math.min(...vertices.map(p => p[0])), ay = Math.min(...vertices.map(p => p[1]));
  const aw = Math.max(...vertices.map(p => p[0])) - ax, ah = Math.max(...vertices.map(p => p[1])) - ay;
  slide.shapes.add({name: `${name} arrow`, geometry: 'custom', position: {left: ax, top: ay, width: aw, height: ah}, fill: color, line: noLine,
    customPaths: [{width: aw, height: ah, commands: [...vertices.map(([x, y], i) => ({[i ? 'lineTo' : 'moveTo']: {x: x - ax, y: y - ay}})), {close: {}}]}]});
}
function logoCommands(d) {
  const tokens = d.match(/[A-Za-z]|[-+]?(?:\d*\.?\d+)(?:[eE][-+]?\d+)?/g);
  let i = 0, command;
  const commands = [], number = () => Number(tokens[i++]);
  while (i < tokens.length) {
    if (/^[A-Za-z]$/.test(tokens[i])) command = tokens[i++];
    if (command === 'M') { commands.push({moveTo: {x: number(), y: number()}}); command = 'L'; }
    else if (command === 'L') commands.push({lineTo: {x: number(), y: number()}});
    else if (command === 'C') commands.push({cubicBezTo: {x1: number(), y1: number(), x2: number(), y2: number(), x: number(), y: number()}});
    else if (command === 'Z') { commands.push({close: {}}); command = null; }
    else throw new Error(`Unsupported official logo command: ${command}`);
  }
  return commands;
}
async function addLogo(slide, system, x, y, color) {
  slide.shapes.add({name: `${system.name} logo disc`, geometry: 'ellipse', position: {left: x - 27, top: y - 27, width: 54, height: 54}, fill: '#FFFFFF', line: {style: 'solid', fill: color, width: 1.2}});
  const svg = await fs.readFile(path.join(assets, `${system.key}-logo.svg`), 'utf8');
  const paths = svg.match(/<path\b[^>]*\/>/g);
  if (paths?.length !== 1) throw new Error('Unexpected logo path count.');
  const d = paths[0].match(/\bd="([^"]+)"/)[1], fill = paths[0].match(/\bfill="([^"]+)"/)[1];
  slide.shapes.add({name: `${system.name} official vector logo`, geometry: 'custom', position: {left: x - 20, top: y - 20, width: 40, height: 40}, fill, line: noLine,
    customPaths: [{width: 1254, height: 1254, commands: logoCommands(d)}]});
}
async function panel(slide, p, i, x, y, w) {
  const s = systems[i], color = p.colors[i];
  const mobile = w > 320;
  box(slide, `${s.name} subsystem`, x, y, w, 372, p.panel, p.line);
  await addLogo(slide, s, x + 43, y + 48, p.line);
  text(slide, 'Panel heading', s.verb, x + 86, y + 15, w - 102, 46, 26, color);
  text(slide, `${s.name} name`, s.name, x + 86, y + 62, w - 102, 30, 17.5, p.muted);
  route(slide, `${s.name} header rule`, [[x + 16, y + 102], [x + w - 16, y + 102]], p.line, false, 1);
  text(slide, `${s.name} input`, s.input, x + 16, y + 116, w - 32, 30, mobile ? 17 : 14, p.muted);
  if (i === 0) {
    text(slide, 'Execution components', 'Models, tools, skills & memory', x + 16, y + 157, w - 32, 32, mobile ? 17.5 : 15, p.ink);
    const nw = (w - 68) / 3, starts = [x + 16, x + 34 + nw, x + 52 + 2 * nw];
    for (let n = 0; n < 3; n++) {
      box(slide, ['Planning', 'Tool action', 'Result check'][n], starts[n], y + 212, nw, 40, p.inset);
      text(slide, 'Execution step', ['Plan', 'Act', 'Check'][n], starts[n], y + 217, nw, 32, mobile ? 18 : 15.5, p.ink, 'center');
      if (n < 2) route(slide, 'Execution sequence', [[starts[n] + nw + 2, y + 232], [starts[n + 1] - 2, y + 232]], color, true);
    }
    route(slide, 'Feedback within the task', [[starts[2] + nw / 2, y + 252], [starts[2] + nw / 2, y + 280], [starts[0] + nw / 2, y + 280], [starts[0] + nw / 2, y + 252]], color, true);
    text(slide, 'Task feedback label', 'Revise within the task', x + 16, y + 289, w - 32, 31, mobile ? 17 : 14, p.muted, 'center');
  } else if (i === 1) {
    for (const [n, heading, detail] of [[0, 'Verifier scores', 'Explicit task contracts'], [1, 'Failures & ablations', 'Tool, skill & memory effects'], [2, 'Efficiency', 'Tokens, time & resources']]) {
      text(slide, 'Panel heading', heading, x + 16, y + 156 + n * 54, w - 32, 31, mobile ? 18.5 : 17, p.ink);
      text(slide, 'Measurement detail', detail, x + 16, y + 183 + n * 54, w - 32, 30, mobile ? 16.5 : 14, p.muted);
    }
  } else {
    const lane = (w - 48) / 2;
    for (let n = 0; n < 2; n++) {
      const lx = x + 16 + n * (lane + 16);
      box(slide, n ? 'Model optimization' : 'Harness optimization', lx, y + 158, lane, 122, p.inset);
      text(slide, 'Panel heading', n ? 'Model' : 'Harness', lx + 12, y + 171, lane - 24, 34, mobile ? 18.5 : 16.5, p.ink);
      const methods = n ? (mobile ? 'SFT, DPO\nGRPO, CoDaPO' : 'SFT, DPO\nGRPO\nCoDaPO') : 'Prompts, skills\nWorkflows';
      text(slide, 'Optimization targets', methods, lx + 12, y + (mobile ? 213 : 204), lane - 24, mobile ? 64 : 74, mobile ? 16.5 : 13, p.muted);
    }
    const step = (w - 56) / 3;
    for (let n = 0; n < 3; n++) {
      const sx = x + 16 + n * (step + 12);
      text(slide, 'Candidate selection step', ['Propose', 'Evaluate', 'Select'][n], sx, y + 291, step, 31, mobile ? 17 : 13, color, 'center');
      if (n < 2) route(slide, 'Candidate selection sequence', [[sx + step, y + 304], [sx + step + 12, y + 304]], color, true);
    }
  }
  box(slide, `${s.name} output port`, x + 16, y + 326, w - 32, 32, p.inset);
  text(slide, `${s.name} output`, s.output, x + 20, y + 327, w - 40, 31, mobile ? 17 : 14.5, color, 'center');
}
async function makeSlide(presentation, dark, mobile = false) {
  const p = palette(dark);
  const layout = presentation.layouts.add(`${dark ? 'Dark' : 'Light'} technical diagram`);
  const title = defineLayoutSlot(layout, {name: 'Title', type: 'title', index: 0,
    position: {left: mobile ? 64 : 48, top: 28, width: mobile ? 472 : 1104, height: mobile ? 80 : 52}, style: style(mobile ? 24.5 : 28, p.ink)});
  const subtitle = defineLayoutSlot(layout, {name: 'Subtitle', type: 'subtitle', index: 1,
    position: {left: mobile ? 64 : 48, top: 83, width: mobile ? 472 : 1104, height: 34}, style: style(mobile ? 16 : 17.5, p.muted)});
  const slide = presentation.slides.add({layoutId: layout.id});
  slide.background.fill = p.bg;
  const titleShape = fillLayoutSlot(slide, title, 'Inside the Alpha loop');
  const subtitleShape = fillLayoutSlot(slide, subtitle, mobile ? 'Execution, evidence & updates' : 'Execute tasks, inspect the evidence, and select the next version');
  // Explicit styles also keep the PNG renderer faithful to the layout slots.
  titleShape.text.style = style(mobile ? 24.5 : 28, p.ink);
  subtitleShape.text.style = style(mobile ? 16 : 17.5, p.muted);
  const xs = mobile ? [64, 64, 64] : [48, 440, 832];
  const ys = mobile ? [140, 564, 988] : [140, 140, 140];
  const w = mobile ? 472 : 320;
  for (let i = 0; i < 3; i++) await panel(slide, p, i, xs[i], ys[i], w);
  for (let i = 0; i < 2; i++) {
    const points = mobile
      ? [[300, ys[i] + 372], [300, ys[i + 1]]]
      : [[xs[i] + w, 482], [xs[i + 1], 482]];
    route(slide, i ? 'Evaluation evidence to optimization' : 'Execution evidence to measurement', points, p.colors[i], true, 2);
  }
  const feedback = mobile
    ? [[536, 1330], [570, 1330], [570, 1408], [26, 1408], [26, 326], [64, 326]]
    : [[992, 512], [992, 562], [208, 562], [208, 512]];
  route(slide, 'Selected updates affect future runs', feedback, p.colors[2], true, 2);
  const captionX = mobile ? 72 : 366, captionY = mobile ? 1387 : 541, captionW = mobile ? 456 : 468;
  box(slide, 'Feedback caption background', captionX, captionY, captionW, 38, p.bg);
  text(slide, 'Feedback caption', 'Selected updates for the next run', captionX, captionY + 6, captionW, 32, mobile ? 17 : 16, p.colors[2], 'center');
  slide.speakerNotes.text = makeSpeakerNotesParagraphs({
    cues: [
      'The diagram summarizes complementary responsibilities and the evidence exchanged between the three systems, rather than prescribing one compulsory deployment topology.',
      'Apollo checks and revises the current task. Hebe compares versioned model or harness candidates for later runs. Diana supplies verifiable scores, diagnostics, and resource measurements.',
      'Model and harness methods shown are supported examples, not a claim that all methods run together or that improvement is guaranteed. Candidate evaluation and selection operate within a defined budget.',
    ], sources: sourceNotes,
  });
  return slide;
}
const desktop = Presentation.create({slideSize: {width: 1200, height: 620}});
for (const dark of [false, true]) {
  const theme = dark ? 'dark' : 'light';
  const slide = await makeSlide(desktop, dark);
  const png = await desktop.export({slide, format: 'png', scale: 2});
  await fs.writeFile(path.join(work, 'output', dark ? 'alpha-systems-loop-dark.png' : 'alpha-systems-loop.png'), new Uint8Array(await png.arrayBuffer()));
  const mobile = Presentation.create({slideSize: {width: 600, height: 1448}});
  const mobileSlide = await makeSlide(mobile, dark, true);
  const mobilePng = await mobile.export({slide: mobileSlide, format: 'png', scale: 2});
  await fs.writeFile(path.join(work, 'output', `alpha-systems-loop-mobile-${theme}.png`), new Uint8Array(await mobilePng.arrayBuffer()));
}
const candidatePath = path.join(work, 'build/candidate.pptx');
await (await PresentationFile.exportPptx(desktop)).save(candidatePath);
const result = await finalizePresentation({
  workspaceDir: work, candidatePath, finalPath: path.join(work, 'output/alpha-systems-loop.pptx'),
  pythonExecutable: process.env.RUNTIME_PYTHON || 'python3',
  integrityValidatorPath: path.join(skillDir, 'container_tools/inspect_presentation_package_integrity.py'),
  layoutValidatorPath: path.join(skillDir, 'container_tools/inspect_presentation_layout_geometry.py'),
  requestedSlideCount: 2, layoutArgs: ['--expected-slide-size-emu', '11430000,5905500', '--validate-bullet-geometry'],
  fontPolicy: {basis: 'user_request', families: [font], requestQuote: '统一成这版的字体和配色'},
  verifyArtifactToolImport: true, receiptPath: path.join(work, 'build/validation.json'),
});
console.log(JSON.stringify({font, integrity: result.packageIntegrity.status, layoutFindings: result.presentationLayout.finding_count, imported: result.firstPartyImport.passed}));
