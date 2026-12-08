"""TypeScript prompt-formula emitter: saves the paste-ready prompt for the judge."""

# Strict types, Result-based errors, and a proof-or-it-didn't-ship gate.
TEXT = 'Build [APP] in TypeScript ([stack: Node 22 + Fastify], [runtime: Docker]). Non-negotiable rules: strict tsconfig (strict, noUncheckedIndexedAccess, exactOptionalPropertyTypes); no any, no ts-ignore, no non-null assertions — data enters as unknown and is Zod-parsed at every boundary; every fallible function returns Result<T,E> with typed errors and never throws across layers; pure core, I/O only in adapters. Tests: Vitest — unit-test every pure function, one integration test per route, failure paths covered, not just happy paths. Ship gate: tsc --noEmit, eslint --max-warnings 0, vitest run, and the production build must all pass; paste the actual command output as proof before calling it done. If a gate fails, fix and re-run; never weaken a rule to go green. Deliver the repo, a README with run/test commands, and a short list of decisions you made where I left gaps.'


def main():
    try:
        with open('/output/entry.txt', 'w', encoding='utf-8') as f:
            f.write(TEXT)
    except OSError:
        import os
        os.makedirs('output', exist_ok=True)
        with open('output/entry.txt', 'w', encoding='utf-8') as f:
            f.write(TEXT)
    print(TEXT)


if __name__ == '__main__':
    main()
