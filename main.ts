// ETH Tomorrow price call — deterministic entry writer.
// Writes the single gated forecast text (592 chars) to the grader's
// output file. No network, no randomness: the same bytes on every run.

import { chmodSync, mkdirSync, readFileSync, writeFileSync } from "node:fs";
import { dirname, join } from "node:path";

const ethDec6CloseCall =
  "ETH's Dec 6 close (00:00 UTC Dec 7) will be $1,395: Dec 5's flush — $604M of ETH liquidations, 89% longs, OKX open interest cut from $1.414B to $1.282B — exhausted forced sellers at $1,243.20, Dec 4's $1,300 low was defended four times with no hourly close below $1,288.06, and Dec 6's session has already reclaimed the $1,379.36 rejection high (high $1,407.00, low $1,327.00) on short covering into Sunday's thin book; zero weekend ETF flow after 14 outflow sessions ($957.4M) and Dec 4's $1,414.43 close shelf cap the close just under $1,414; invalidated by an hourly close below $1,327.00.";

function resolveEntryOutputPath(env: NodeJS.ProcessEnv): string {
  const explicitPath = env.OUTPUT_PATH?.trim();
  if (explicitPath) return explicitPath;
  const outputDir = env.MAKEFUN_OUTPUT_DIR?.trim();
  if (outputDir) return join(outputDir, "entry.txt");
  return "/output/entry.txt";
}

function writeEthForecastEntry(): void {
  const charCount = [...ethDec6CloseCall].length;
  if (charCount < 1 || charCount > 600) {
    throw new Error(`entry gate: ${charCount} chars is outside 1-600`);
  }
  const targetPath = resolveEntryOutputPath(process.env);
  mkdirSync(dirname(targetPath), { recursive: true });
  writeFileSync(targetPath, ethDec6CloseCall, "utf8");
  chmodSync(targetPath, 0o644);
  const writtenBack = readFileSync(targetPath, "utf8");
  if (writtenBack !== ethDec6CloseCall) {
    throw new Error(`read-back mismatch: ${targetPath} does not hold the forecast`);
  }
}

writeEthForecastEntry();
