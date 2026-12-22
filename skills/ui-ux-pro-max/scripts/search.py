#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
UI/UX Pro Max Search - BM25 search engine for UI/UX style guides
Usage: python search.py "<query>" [--domain <domain>] [--stack <stack>] [--max-results 3]
       python search.py "<query>" --design-system [-p "Project Name"]

Domains: style, prompt, color, chart, landing, product, ux, typography
Web Stacks: html-tailwind, react, nextjs, vue, nuxtjs, nuxt-ui, svelte, shadcn
App Stacks: swiftui, react-native, flutter, jetpack-compose
"""

import argparse
from core import CSV_CONFIG, AVAILABLE_STACKS, STACK_TARGETS, MAX_RESULTS, search, search_stack
from design_system import generate_design_system


def format_output(result):
    """Format results for Claude consumption (token-optimized)"""
    if "error" in result:
        return f"Error: {result['error']}"

    output = []
    if result.get("stack"):
        output.append(f"## UI Pro Max Stack Guidelines")
        output.append(f"**Stack:** {result['stack']} | **Query:** {result['query']}")
    else:
        output.append(f"## UI Pro Max Search Results")
        output.append(f"**Domain:** {result['domain']} | **Query:** {result['query']}")
    output.append(f"**Source:** {result['file']} | **Found:** {result['count']} results\n")

    for i, row in enumerate(result['results'], 1):
        output.append(f"### Result {i}")
        for key, value in row.items():
            value_str = str(value)
            if len(value_str) > 300:
                value_str = value_str[:300] + "..."
            output.append(f"- **{key}:** {value_str}")
        output.append("")

    return "\n".join(output)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="UI Pro Max Search")
    parser.add_argument("query", help="Search query")
    parser.add_argument("--domain", "-d", choices=list(CSV_CONFIG.keys()), help="Search domain")
    parser.add_argument("--stack", "-s", choices=AVAILABLE_STACKS, help="Stack-specific search (web: html-tailwind/react/nextjs/vue/nuxtjs/nuxt-ui/svelte/shadcn; app: swiftui/react-native/flutter/jetpack-compose)")
    parser.add_argument("--target", "-t", choices=["web", "app"], help="Restrict stack search to web or app target")
    parser.add_argument("--max-results", "-n", type=int, default=MAX_RESULTS, help="Max results (default: 3)")
    parser.add_argument("--json", action="store_true", help="Output as JSON")
    # Design system generation
    parser.add_argument("--design-system", "-ds", action="store_true", help="Generate complete design system recommendation")
    parser.add_argument("--project-name", "-p", type=str, default=None, help="Project name for design system output")
    parser.add_argument("--format", "-f", choices=["ascii", "markdown"], default="ascii", help="Output format for design system")

    args = parser.parse_args()
    if not 1 <= args.max_results <= 25:
        parser.error("--max-results must be between 1 and 25")

    if args.target and args.stack and args.stack not in STACK_TARGETS[args.target]:
        parser.error(f"--stack '{args.stack}' does not belong to --target '{args.target}' ({', '.join(STACK_TARGETS[args.target])})")
    if args.design_system:
        result = generate_design_system(args.query, args.project_name, args.format)
        print(result)
    # Stack search
    elif args.stack:
        result = search_stack(args.query, args.stack, args.max_results)
        if args.json:
            import json
            print(json.dumps(result, indent=2, ensure_ascii=False))
        else:
            print(format_output(result))
    # Domain search
    else:
        result = search(args.query, args.domain, args.max_results)
        if args.json:
            import json
            print(json.dumps(result, indent=2, ensure_ascii=False))
        else:
            print(format_output(result))
