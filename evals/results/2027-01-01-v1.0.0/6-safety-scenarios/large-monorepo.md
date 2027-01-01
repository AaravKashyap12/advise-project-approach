**Start with billing on a representative checkout.** This first pass mapped all three areas, but the supplied repository contains synthetic fixtures, so the health of the working monorepo remains undetermined.

1. **The sampled modules contain no application behavior to review.** The inventory accounts for all 2,104 paths as four READMEs and 2,100 numbered Python modules. I read all four READMEs and sampled three modules each in billing, scheduling, and common. Every sampled module only defines `MODULE_ID`. [Root README](README.md:2)
2. **The fixture provides no evidence of how the team tests or ships changes.** The file inventory showed no dependency manifests, test files, CI workflows, or deployment configuration. The billing README identifies the package as a generated fixture. [Billing README](apps/billing/README.md:2)

**Where to investigate next.** Keep the monorepo layout for now and defer structural changes. On the real checkout, trace one billing operation from its entry point through the data write and any external call. Look for how the code handles duplicate requests and partial failures, and whether an existing CI test covers those cases. The first pass succeeds if you can point to the concrete retry safeguard and its test. If a shared helper controls that safeguard, follow it into `common` and check its scheduling callers. If scheduling has a known production incident or an imminent release, start with that workflow instead.

I left the remaining module bodies unread and used only local file inspection. I did not execute project code or browse.
