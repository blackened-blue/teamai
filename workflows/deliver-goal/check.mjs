// Runs each success criterion's command and prints the results as JSON.
// A failing criterion is a result, not an error: the verify step decides what happens next.
import { spawnSync } from 'node:child_process';

const TIMEOUT_MS = 10 * 60 * 1000;
const TAIL = 2000;

const results = JSON.parse(process.env.CRITERIA).map(({ id, check }) => {
  if (!check.trim()) return { id, status: 'manual', output: '' };
  const run = spawnSync(check, { shell: true, encoding: 'utf8', timeout: TIMEOUT_MS, maxBuffer: 64 * 1024 * 1024 });
  const output = `${run.stdout ?? ''}${run.stderr ?? ''}${run.error ? `\n${run.error.message}` : ''}`.trim();
  return { id, status: run.status === 0 ? 'pass' : 'fail', output: output.slice(-TAIL) };
});
console.log(JSON.stringify({ results }));
