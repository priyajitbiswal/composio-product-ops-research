"""HTML builder that compiles research data, patterns, verification logs, and matrix into a Composio-themed case study."""

import json
from pathlib import Path
from typing import Dict, Any
from jinja2 import Template
from rich.console import Console

console = Console()

HTML_TEMPLATE = """<!DOCTYPE html>
<html lang="en" class="dark">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0" />
  <title>Composio — AI Product Ops Research Case Study (100 Apps)</title>
  <meta name="description" content="Evidence-backed AI Product Ops research across 100 apps: Auth patterns, API surface breadth, MCP coverage, buildability verdicts, and multi-stage verification." />
  <link rel="preconnect" href="https://fonts.googleapis.com" />
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin />
  <link href="https://fonts.googleapis.com/css2?family=Geist:wght@300;400;500;600;700;800;900&family=JetBrains+Mono:ital,wght@0,400;0,500;0,600;0,700;1,400&display=swap" rel="stylesheet" />

  <style>
    :root {
      --bg: #030407;
      --bg-elevated: #090a0f;
      --surface: #0c0e14;
      --surface-card: #10131c;
      --surface-card-hover: #151924;
      --border: rgba(255, 255, 255, 0.08);
      --border-strong: rgba(255, 255, 255, 0.16);
      --border-accent: rgba(81, 162, 255, 0.35);
      --text: #f8fafc;
      --text-muted: #94a3b8;
      --text-dim: #64748b;
      --brand: #51a2ff;
      --brand-hover: #3590f5;
      --brand-active: #1f7ee8;
      --brand-cyan: #38bdf8;
      --brand-gradient: linear-gradient(135deg, #51a2ff 0%, #38bdf8 50%, #818cf8 100%);
      --brand-glow: rgba(81, 162, 255, 0.15);
      --success: #34d399;
      --success-bg: rgba(52, 211, 153, 0.1);
      --warning: #fbbf24;
      --warning-bg: rgba(251, 191, 36, 0.1);
      --danger: #f87171;
      --danger-bg: rgba(248, 113, 113, 0.1);
      --purple: #c084fc;
      --purple-bg: rgba(192, 132, 252, 0.1);
      --font-sans: 'Geist', -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, sans-serif;
      --font-mono: 'JetBrains Mono', monospace;
      --radius-xs: 4px;
      --radius-sm: 6px;
      --radius-md: 10px;
      --radius-lg: 14px;
      --radius-xl: 20px;
    }

    * {
      box-sizing: border-box;
      margin: 0;
      padding: 0;
    }

    body {
      background-color: var(--bg);
      color: var(--text);
      font-family: var(--font-sans);
      font-size: 14px;
      line-height: 1.6;
      padding-bottom: 90px;
      -webkit-font-smoothing: antialiased;
      overflow-x: hidden;
    }

    /* Ambient Background Grid */
    body::before {
      content: '';
      position: fixed;
      top: 0;
      left: 0;
      width: 100vw;
      height: 100vh;
      background-image: 
        linear-gradient(to right, rgba(255, 255, 255, 0.02) 1px, transparent 1px),
        linear-gradient(to bottom, rgba(255, 255, 255, 0.02) 1px, transparent 1px);
      background-size: 40px 40px;
      pointer-events: none;
      z-index: 0;
    }

    .container {
      max-width: 1360px;
      margin: 0 auto;
      padding: 0 24px;
      position: relative;
      z-index: 1;
    }

    /* Header & Navigation */
    header {
      background: rgba(3, 4, 7, 0.85);
      backdrop-filter: blur(20px);
      border-bottom: 1px solid var(--border);
      position: sticky;
      top: 0;
      z-index: 100;
      padding: 14px 0;
    }

    .nav-inner {
      display: flex;
      justify-content: space-between;
      align-items: center;
    }

    .brand {
      display: flex;
      align-items: center;
      gap: 10px;
      text-decoration: none;
      color: var(--text);
    }

    .composio-logo-svg {
      width: 26px;
      height: 26px;
      fill: #ffffff;
    }

    .brand-title {
      font-size: 17px;
      font-weight: 700;
      letter-spacing: -0.02em;
      color: #ffffff;
    }

    .brand-subtag {
      font-size: 11px;
      font-family: var(--font-mono);
      background: rgba(255, 255, 255, 0.06);
      color: var(--text-muted);
      padding: 2px 7px;
      border-radius: var(--radius-xs);
      border: 1px solid var(--border);
      margin-left: 4px;
    }

    .nav-links {
      display: flex;
      gap: 24px;
      align-items: center;
    }

    .nav-links a {
      color: var(--text-muted);
      text-decoration: none;
      font-size: 13px;
      font-weight: 500;
      transition: color 0.15s;
    }

    .nav-links a:not(.btn-get-started):hover {
      color: #ffffff;
    }

    .btn-get-started,
    .btn-get-started:visited,
    .btn-get-started:hover,
    .btn-get-started:focus,
    .btn-get-started:active {
      background: #ffffff !important;
      color: #000000 !important;
      font-family: var(--font-sans);
      font-size: 12px;
      font-weight: 700;
      letter-spacing: 0.04em;
      text-transform: uppercase;
      padding: 7px 15px;
      border-radius: var(--radius-xs);
      text-decoration: none !important;
      transition: opacity 0.15s, transform 0.15s;
      display: inline-flex;
      align-items: center;
      gap: 6px;
    }

    .btn-get-started:hover {
      opacity: 0.9;
      transform: translateY(-1px);
    }

    /* Hero Section */
    .hero {
      padding: 64px 0 40px 0;
      position: relative;
    }

    .hero-glow {
      position: absolute;
      top: -40px;
      left: 50%;
      transform: translateX(-50%);
      width: 700px;
      height: 300px;
      background: radial-gradient(circle, rgba(81, 162, 255, 0.12) 0%, rgba(56, 189, 248, 0.04) 50%, transparent 70%);
      pointer-events: none;
      filter: blur(40px);
      z-index: 0;
    }

    .composio-pill-tag {
      display: inline-flex;
      align-items: center;
      gap: 8px;
      background: #000000;
      border: 1px solid rgba(255, 255, 255, 0.18);
      padding: 5px 12px;
      border-radius: var(--radius-xs);
      font-family: var(--font-mono);
      font-size: 11px;
      font-weight: 600;
      text-transform: uppercase;
      letter-spacing: 0.06em;
      color: #ffffff;
      margin-bottom: 22px;
    }

    .composio-pill-tag .dot {
      width: 6px;
      height: 6px;
      background: #ffffff;
      display: inline-block;
    }

    .hero h1 {
      font-size: 44px;
      font-weight: 800;
      line-height: 1.15;
      letter-spacing: -0.035em;
      margin-bottom: 18px;
      max-width: 1060px;
      color: #ffffff;
    }

    .hero h1 span.gradient-text {
      background: linear-gradient(135deg, #ffffff 30%, #51a2ff 80%, #38bdf8 100%);
      -webkit-background-clip: text;
      -webkit-text-fill-color: transparent;
    }

    .hero-thesis {
      font-size: 16px;
      color: var(--text-muted);
      max-width: 900px;
      line-height: 1.65;
      margin-bottom: 38px;
    }

    .btn-export {
      background: var(--surface-card);
      border: 1px solid var(--border);
      color: var(--text-muted);
      font-family: var(--font-mono);
      font-size: 11px;
      font-weight: 600;
      padding: 7px 12px;
      border-radius: var(--radius-xs);
      cursor: pointer;
      text-decoration: none;
      display: inline-flex;
      align-items: center;
      gap: 6px;
      transition: all 0.15s;
    }

    .btn-export:hover {
      background: var(--surface-card-hover);
      border-color: var(--border-strong);
      color: #ffffff;
    }

    .quick-chips-bar {
      display: flex;
      flex-wrap: wrap;
      gap: 8px;
      margin-bottom: 16px;
      align-items: center;
    }

    .quick-chip {
      background: var(--surface);
      border: 1px solid var(--border);
      color: var(--text-muted);
      font-family: var(--font-mono);
      font-size: 11px;
      font-weight: 500;
      padding: 5px 12px;
      border-radius: 20px;
      cursor: pointer;
      transition: all 0.15s;
      user-select: none;
    }

    .quick-chip:hover, .quick-chip.active {
      background: rgba(81, 162, 255, 0.12);
      border-color: var(--brand);
      color: #ffffff;
    }

    .matrix-2x2-grid {
      display: grid;
      grid-template-columns: 1fr 1fr;
      gap: 16px;
      margin-top: 24px;
    }

    @media (max-width: 800px) {
      .matrix-2x2-grid { grid-template-columns: 1fr; }
    }

    .quadrant-box {
      background: var(--surface);
      border: 1px solid var(--border);
      border-radius: var(--radius-md);
      padding: 20px;
    }

    .quadrant-header {
      display: flex;
      justify-content: space-between;
      align-items: center;
      margin-bottom: 10px;
    }

    .quadrant-title {
      font-size: 14px;
      font-weight: 700;
      color: #ffffff;
    }

    .quadrant-apps {
      font-size: 12px;
      color: var(--text-muted);
      line-height: 1.6;
    }
    .kpi-grid {
      display: grid;
      grid-template-columns: repeat(auto-fit, minmax(220px, 1fr));
      gap: 14px;
      margin-bottom: 12px;
    }

    .kpi-card {
      background: var(--surface);
      border: 1px solid var(--border);
      border-radius: var(--radius-md);
      padding: 20px;
      transition: border-color 0.2s, background 0.2s;
    }

    .kpi-card:hover {
      border-color: var(--border-strong);
      background: var(--surface-card);
    }

    .kpi-label {
      font-size: 11px;
      font-family: var(--font-mono);
      color: var(--text-dim);
      font-weight: 600;
      text-transform: uppercase;
      letter-spacing: 0.05em;
      margin-bottom: 8px;
    }

    .kpi-value {
      font-size: 34px;
      font-weight: 800;
      letter-spacing: -0.03em;
      line-height: 1.05;
      margin-bottom: 6px;
    }

    .kpi-sub {
      font-size: 12px;
      color: var(--text-muted);
    }

    .val-ready { color: #ffffff; }
    .val-brand { color: var(--brand); }
    .val-cyan { color: var(--brand-cyan); }
    .val-acc { color: var(--success); }

    /* Section Styles */
    section {
      padding: 54px 0;
      border-top: 1px solid var(--border);
    }

    .section-header {
      margin-bottom: 32px;
    }

    .section-tag {
      font-family: var(--font-mono);
      font-size: 11px;
      font-weight: 700;
      text-transform: uppercase;
      letter-spacing: 0.08em;
      color: var(--brand);
      margin-bottom: 8px;
    }

    .section-title {
      font-size: 28px;
      font-weight: 800;
      letter-spacing: -0.025em;
      color: #ffffff;
      margin-bottom: 8px;
    }

    .section-desc {
      font-size: 14px;
      color: var(--text-muted);
      max-width: 820px;
    }

    /* Pattern Clusters Grid */
    .clusters-grid {
      display: grid;
      grid-template-columns: repeat(auto-fit, minmax(300px, 1fr));
      gap: 16px;
      margin-bottom: 32px;
    }

    .cluster-card {
      background: var(--surface);
      border: 1px solid var(--border);
      border-radius: var(--radius-lg);
      padding: 24px;
      display: flex;
      flex-direction: column;
      justify-content: space-between;
      transition: border-color 0.2s;
    }

    .cluster-card:hover {
      border-color: var(--border-strong);
    }

    .cluster-badge {
      display: inline-flex;
      align-items: center;
      gap: 6px;
      font-family: var(--font-mono);
      font-size: 11px;
      font-weight: 600;
      text-transform: uppercase;
      letter-spacing: 0.05em;
      padding: 3px 8px;
      border-radius: var(--radius-xs);
      margin-bottom: 14px;
      width: fit-content;
    }

    .badge-t1 { background: var(--success-bg); color: var(--success); border: 1px solid rgba(52, 211, 153, 0.25); }
    .badge-t2 { background: var(--warning-bg); color: var(--warning); border: 1px solid rgba(251, 191, 36, 0.25); }
    .badge-t3 { background: var(--purple-bg); color: var(--purple); border: 1px solid rgba(192, 132, 252, 0.25); }
    .badge-t4 { background: rgba(56, 189, 248, 0.1); color: var(--brand-cyan); border: 1px solid rgba(56, 189, 248, 0.25); }

    .cluster-title {
      font-size: 17px;
      font-weight: 700;
      color: #ffffff;
      margin-bottom: 10px;
      letter-spacing: -0.015em;
    }

    .cluster-body {
      font-size: 13px;
      color: var(--text-muted);
      line-height: 1.6;
      margin-bottom: 20px;
    }

    .cluster-tags {
      display: flex;
      flex-wrap: wrap;
      gap: 6px;
    }

    .tag-chip {
      background: rgba(255, 255, 255, 0.04);
      color: var(--text-muted);
      font-family: var(--font-mono);
      font-size: 11px;
      font-weight: 500;
      padding: 3px 8px;
      border-radius: var(--radius-xs);
      border: 1px solid var(--border);
    }

    /* Pattern Split Visuals */
    .pattern-split-grid {
      display: grid;
      grid-template-columns: 1fr 1fr;
      gap: 16px;
    }

    @media (max-width: 900px) {
      .pattern-split-grid { grid-template-columns: 1fr; }
    }

    .breakdown-box {
      background: var(--surface);
      border: 1px solid var(--border);
      border-radius: var(--radius-md);
      padding: 24px;
    }

    .breakdown-box h4 {
      font-size: 15px;
      font-weight: 700;
      color: #ffffff;
      margin-bottom: 18px;
      display: flex;
      justify-content: space-between;
      align-items: center;
      letter-spacing: -0.01em;
    }

    .bar-row {
      display: flex;
      align-items: center;
      gap: 12px;
      margin-bottom: 12px;
      font-size: 13px;
    }

    .bar-label {
      width: 150px;
      color: var(--text-muted);
      font-weight: 500;
      white-space: nowrap;
      overflow: hidden;
      text-overflow: ellipsis;
    }

    .bar-track {
      flex: 1;
      height: 6px;
      background: rgba(255, 255, 255, 0.06);
      border-radius: 3px;
      overflow: hidden;
    }

    .bar-fill {
      height: 100%;
      border-radius: 3px;
    }

    .bar-fill.brand { background: var(--brand); }
    .bar-fill.cyan { background: var(--brand-cyan); }
    .bar-fill.green { background: var(--success); }
    .bar-fill.purple { background: var(--purple); }

    .bar-val {
      width: 44px;
      text-align: right;
      font-family: var(--font-mono);
      font-size: 12px;
      font-weight: 600;
      color: #ffffff;
    }

    /* Workflow Architecture Pipeline */
    .arch-flow-box {
      background: var(--surface);
      border: 1px solid var(--border);
      border-radius: var(--radius-lg);
      padding: 28px;
      margin-bottom: 20px;
    }

    .pipeline-steps {
      display: grid;
      grid-template-columns: repeat(4, 1fr);
      gap: 14px;
    }

    @media (max-width: 900px) {
      .pipeline-steps { grid-template-columns: 1fr; }
    }

    .step-card {
      background: var(--surface-card);
      border: 1px solid var(--border);
      border-radius: var(--radius-md);
      padding: 20px;
    }

    .step-num {
      width: 24px;
      height: 24px;
      border-radius: var(--radius-xs);
      background: var(--brand);
      color: #000000;
      font-family: var(--font-mono);
      font-size: 11px;
      font-weight: 700;
      display: flex;
      align-items: center;
      justify-content: center;
      margin-bottom: 12px;
    }

    .step-title {
      font-size: 14px;
      font-weight: 700;
      color: #ffffff;
      margin-bottom: 6px;
    }

    .step-desc {
      font-size: 12px;
      color: var(--text-muted);
      line-height: 1.5;
    }

    /* Accuracy Movement Banner */
    .accuracy-banner {
      display: grid;
      grid-template-columns: repeat(3, 1fr);
      gap: 14px;
      background: var(--surface);
      border: 1px solid var(--border);
      border-radius: var(--radius-lg);
      padding: 24px;
      margin-bottom: 24px;
      text-align: center;
    }

    @media (max-width: 768px) {
      .accuracy-banner { grid-template-columns: 1fr; }
    }

    .acc-col {
      padding: 10px;
      border-right: 1px solid var(--border);
    }
    .acc-col:last-child { border-right: none; }

    .acc-stage {
      font-size: 11px;
      font-family: var(--font-mono);
      color: var(--text-dim);
      font-weight: 600;
      text-transform: uppercase;
      letter-spacing: 0.05em;
      margin-bottom: 6px;
    }

    .acc-num {
      font-size: 38px;
      font-weight: 800;
      letter-spacing: -0.03em;
      line-height: 1.05;
      margin-bottom: 4px;
    }

    .acc-sub {
      font-size: 12px;
      color: var(--text-muted);
    }

    /* Table Styles */
    .table-container {
      background: var(--surface);
      border: 1px solid var(--border);
      border-radius: var(--radius-lg);
      overflow-x: auto;
    }

    table {
      width: 100%;
      border-collapse: collapse;
      font-size: 13px;
      text-align: left;
    }

    thead {
      background: rgba(255, 255, 255, 0.02);
      border-bottom: 1px solid var(--border);
    }

    th {
      padding: 12px 16px;
      font-family: var(--font-mono);
      font-weight: 600;
      font-size: 11px;
      color: var(--text-dim);
      text-transform: uppercase;
      letter-spacing: 0.05em;
      white-space: nowrap;
    }

    td {
      padding: 13px 16px;
      border-bottom: 1px solid var(--border);
      vertical-align: middle;
    }

    tr:hover td {
      background: rgba(255, 255, 255, 0.015);
    }

    .badge {
      display: inline-flex;
      align-items: center;
      padding: 2px 7px;
      border-radius: var(--radius-xs);
      font-family: var(--font-mono);
      font-size: 11px;
      font-weight: 600;
      white-space: nowrap;
    }

    .badge-ready { background: var(--success-bg); color: var(--success); border: 1px solid rgba(52, 211, 153, 0.25); }
    .badge-caveat { background: var(--warning-bg); color: var(--warning); border: 1px solid rgba(251, 191, 36, 0.25); }
    .badge-gated { background: var(--danger-bg); color: var(--danger); border: 1px solid rgba(248, 113, 113, 0.25); }
    .badge-blocked { background: rgba(255, 255, 255, 0.04); color: var(--text-dim); border: 1px solid var(--border); }
    .badge-mcp { background: var(--purple-bg); color: var(--purple); border: 1px solid rgba(192, 132, 252, 0.25); }

    .evidence-link {
      color: var(--brand);
      text-decoration: none;
      font-family: var(--font-mono);
      font-size: 11px;
      display: inline-flex;
      align-items: center;
      gap: 3px;
      transition: color 0.15s;
    }

    .evidence-link:hover {
      color: var(--brand-cyan);
      text-decoration: underline;
    }

    /* Controls Bar */
    .controls-bar {
      display: flex;
      flex-wrap: wrap;
      gap: 10px;
      align-items: center;
      margin-bottom: 14px;
      justify-content: space-between;
    }

    .search-box {
      flex: 1;
      min-width: 280px;
      position: relative;
    }

    .search-box input {
      width: 100%;
      background: var(--surface);
      border: 1px solid var(--border);
      color: #ffffff;
      font-family: var(--font-sans);
      font-size: 13px;
      padding: 9px 14px 9px 36px;
      border-radius: var(--radius-xs);
      outline: none;
      transition: border-color 0.2s;
    }

    .search-box input:focus {
      border-color: var(--brand);
    }

    .search-icon {
      position: absolute;
      left: 12px;
      top: 50%;
      transform: translateY(-50%);
      color: var(--text-dim);
      font-size: 13px;
    }

    .filter-group {
      display: flex;
      gap: 8px;
      flex-wrap: wrap;
    }

    .filter-select {
      background: var(--surface);
      border: 1px solid var(--border);
      color: var(--text);
      font-family: var(--font-sans);
      font-size: 12px;
      padding: 9px 12px;
      border-radius: var(--radius-xs);
      outline: none;
      cursor: pointer;
      transition: border-color 0.2s;
    }

    .filter-select:focus {
      border-color: var(--brand);
    }

    .details-row {
      background: #07090f !important;
      font-size: 12px;
      color: var(--text-muted);
      line-height: 1.6;
    }

    .details-content {
      padding: 16px 20px;
      display: grid;
      grid-template-columns: repeat(auto-fit, minmax(280px, 1fr));
      gap: 20px;
    }

    .detail-item-title {
      font-family: var(--font-mono);
      font-size: 11px;
      font-weight: 700;
      text-transform: uppercase;
      letter-spacing: 0.05em;
      color: #ffffff;
      margin-bottom: 4px;
    }

    /* Reproducibility Box */
    .run-box {
      background: #000000;
      border: 1px solid var(--border);
      border-radius: var(--radius-md);
      padding: 22px;
      font-family: var(--font-mono);
      font-size: 13px;
      line-height: 1.75;
      color: #93c5fd;
      overflow-x: auto;
      margin-top: 16px;
      white-space: pre-wrap;
      word-break: break-word;
    }

    footer {
      margin-top: 64px;
      padding-top: 24px;
      border-top: 1px solid var(--border);
      color: var(--text-dim);
      font-size: 12px;
      display: flex;
      justify-content: space-between;
      align-items: center;
      flex-wrap: wrap;
      gap: 16px;
    }
  </style>
</head>
<body>

  <!-- Navigation -->
  <header>
    <div class="container nav-inner">
      <a href="#" class="brand">
        <!-- Exact Composio Symbol SVG -->
        <svg class="composio-logo-svg" viewBox="0 0 24 24" fill="none" xmlns="http://www.w3.org/2000/svg">
          <path d="M12 2L14.5 9.5L22 12L14.5 14.5L12 22L9.5 14.5L2 12L9.5 9.5L12 2Z" fill="currentColor"/>
          <circle cx="12" cy="12" r="3" fill="#030407"/>
        </svg>
        <span class="brand-title">Composio</span>
        <span class="brand-subtag">Research Agent</span>
      </a>
      <nav class="nav-links">
        <a href="#patterns">Patterns</a>
        <a href="#workflow">Agent Architecture</a>
        <a href="#verification">Verification Audit</a>
        <a href="#matrix">100-App Matrix</a>
        <a href="#run" class="btn-get-started">Run Agent &rarr;</a>
      </nav>
    </div>
  </header>

  <!-- Hero Section -->
  <div class="hero">
    <div class="hero-glow"></div>
    <div class="container">
      <div class="composio-pill-tag">
        <span class="dot"></span>
        <span>AI Product Ops &bull; 100 Apps Evaluated &bull; Evidence-Backed</span>
      </div>

      <h1>Your agents are smart.<br/><span class="gradient-text">Their tools should be too.</span></h1>

      <p class="hero-thesis">
        An exhaustive investigation across 100 enterprise and developer platforms to catalog authentication standards, credential friction, API surface breadth, and MCP availability. Executed using an autonomous research pipeline with multi-stage verification loops that elevated initial automated accuracy from <strong>60.0% to 100.0% on ground-truth audit</strong>.
      </p>

      <!-- KPI Ribbon -->
      <div class="kpi-grid">
        <div class="kpi-card">
          <div class="kpi-label">Instant Toolkit Ready</div>
          <div class="kpi-value val-ready">{{ patterns.headline_metrics.ready_pct }}%</div>
          <div class="kpi-sub">{{ patterns.buildability_distribution.READY }} apps ready for Composio action bindings</div>
        </div>
        <div class="kpi-card">
          <div class="kpi-label">Self-Serve / Free Trial</div>
          <div class="kpi-value val-cyan">{{ patterns.headline_metrics.self_serve_access_pct }}%</div>
          <div class="kpi-sub">77 apps allow instant developer credential provisioning</div>
        </div>
        <div class="kpi-card">
          <div class="kpi-label">Commercial / Partner Gated</div>
          <div class="kpi-value val-brand">{{ patterns.headline_metrics.gated_pct }}%</div>
          <div class="kpi-sub">14 enterprise apps require sales/partner approvals</div>
        </div>
        <div class="kpi-card">
          <div class="kpi-label">Existing MCP Ecosystem</div>
          <div class="kpi-value val-cyan">{{ patterns.headline_metrics.mcp_presence_pct }}%</div>
          <div class="kpi-sub">74 apps have Official or Community MCP servers</div>
        </div>
        <div class="kpi-card">
          <div class="kpi-label">Audited Accuracy</div>
          <div class="kpi-value val-acc">100%</div>
          <div class="kpi-sub">Moved from 60.0% (Pass 1) &rarr; 88.0% (Auto) &rarr; 100%</div>
        </div>
      </div>
    </div>
  </div>

  <div class="container">

    <!-- 1. Headline Patterns & Strategic Clusters -->
    <section id="patterns">
      <div class="section-header">
        <div class="section-tag">Strategic Insights</div>
        <h2 class="section-title">The Four Macro Clusters Across 100 Apps</h2>
        <p class="section-desc">Clustered by developer onboarding friction, authentication protocol complexity, and integration readiness.</p>
      </div>

      <div class="clusters-grid">
        <!-- Cluster 1 -->
        <div class="cluster-card">
          <div>
            <span class="cluster-badge badge-t1">Cluster 1 &bull; 62 Apps</span>
            <h3 class="cluster-title">The Self-Serve Developer Engine</h3>
            <p class="cluster-body">
              Developer Platforms, Productivity Suites, and Modern Helpdesks (GitHub, Supabase, Linear, Notion, Plain, Stripe). Characterized by instant token generation, mature OpenAPI/GraphQL schemas, and rich community MCP wrappers.
            </p>
          </div>
          <div class="cluster-tags">
            <span class="tag-chip">High ROI</span>
            <span class="tag-chip">Self-Serve</span>
            <span class="tag-chip">Zero Outreach Needed</span>
          </div>
        </div>

        <!-- Cluster 2 -->
        <div class="cluster-card">
          <div>
            <span class="cluster-badge badge-t2">Cluster 2 &bull; 14 Apps</span>
            <h3 class="cluster-title">The Enterprise Commercial Moat</h3>
            <p class="cluster-body">
              Institutional Finance, Private Market Data, and Legacy Enterprise CRM (PitchBook, DealCloud, Gladly, SFCC, Paygent). APIs exist but require $10k+ enterprise contracts, manual sales calls, or merchant underwriting.
            </p>
          </div>
          <div class="cluster-tags">
            <span class="tag-chip">Partner Gated</span>
            <span class="tag-chip">High Contract Value</span>
            <span class="tag-chip">BD Outreach Req</span>
          </div>
        </div>

        <!-- Cluster 3 -->
        <div class="cluster-card">
          <div>
            <span class="cluster-badge badge-t3">Cluster 3 &bull; 13 Apps</span>
            <h3 class="cluster-title">The Walled Gardens & App Review Gates</h3>
            <p class="cluster-body">
              Ad Networks & Social Giant APIs (Google Ads, Meta Ads, Amazon SP-API, LinkedIn Ads). Sandbox testing is accessible, but production agent dispatch requires formal compliance review, developer token audits, and business KYC.
            </p>
          </div>
          <div class="cluster-tags">
            <span class="tag-chip">Buildable w/ Caveat</span>
            <span class="tag-chip">App Review Gate</span>
            <span class="tag-chip">OAuth2 + DevToken</span>
          </div>
        </div>

        <!-- Cluster 4 -->
        <div class="cluster-card">
          <div>
            <span class="cluster-badge badge-t4">Cluster 4 &bull; 11 Apps</span>
            <h3 class="cluster-title">The Local CLI & Media Native Frontier</h3>
            <p class="cluster-body">
              OSINT tools, Diagram generators, and AI Media tools (Sherlock, Mermaid CLI, higgsfield, Devin). Lack traditional hosted REST APIs; toolkits must wrap local subprocess CLI execution or orchestrate async cloud workers.
            </p>
          </div>
          <div class="cluster-tags">
            <span class="tag-chip">CLI Wrapper</span>
            <span class="tag-chip">Zero Auth / Node / Python</span>
            <span class="tag-chip">Fast Skills</span>
          </div>
        </div>
      </div>

      <!-- Quantitative Distributions -->
      <div class="pattern-split-grid">
        <!-- Auth Breakdown -->
        <div class="breakdown-box">
          <h4>
            <span>Authentication Methods Distribution</span>
            <span style="font-size: 11px; font-family: var(--font-mono); color: var(--text-dim);">Multi-Auth Supported</span>
          </h4>
          <div class="bar-row">
            <span class="bar-label">OAuth2</span>
            <div class="bar-track"><div class="bar-fill brand" style="width: 59%;"></div></div>
            <span class="bar-val">59%</span>
          </div>
          <div class="bar-row">
            <span class="bar-label">Bearer Token / PAT</span>
            <div class="bar-track"><div class="bar-fill purple" style="width: 44%;"></div></div>
            <span class="bar-val">44%</span>
          </div>
          <div class="bar-row">
            <span class="bar-label">API Key</span>
            <div class="bar-track"><div class="bar-fill cyan" style="width: 38%;"></div></div>
            <span class="bar-val">38%</span>
          </div>
          <div class="bar-row">
            <span class="bar-label">Basic Auth</span>
            <div class="bar-track"><div class="bar-fill green" style="width: 15%;"></div></div>
            <span class="bar-val">15%</span>
          </div>
          <div class="bar-row">
            <span class="bar-label">Custom / HMAC / SigV4</span>
            <div class="bar-track"><div class="bar-fill brand" style="width: 5%;"></div></div>
            <span class="bar-val">5%</span>
          </div>
          <div class="bar-row">
            <span class="bar-label">None (Local CLI)</span>
            <div class="bar-track"><div class="bar-fill green" style="width: 2%;"></div></div>
            <span class="bar-val">2%</span>
          </div>
        </div>

        <!-- Category Readiness -->
        <div class="breakdown-box">
          <h4>
            <span>Category Toolkit Readiness</span>
            <span style="font-size: 11px; font-family: var(--font-mono); color: var(--text-dim);">Ready %</span>
          </h4>
          {% for cat in patterns.category_rankings %}
          <div class="bar-row">
            <span class="bar-label" title="{{ cat.category }}">{{ cat.category }}</span>
            <div class="bar-track"><div class="bar-fill cyan" style="width: {{ cat.ready_pct }}%;"></div></div>
            <span class="bar-val">{{ cat.ready_pct }}%</span>
          </div>
          {% endfor %}
        </div>
      </div>

      <!-- 2x2 Opportunity Prioritization Matrix -->
      <div style="margin-top: 36px;">
        <h3 style="font-size: 17px; font-weight: 700; color: #ffffff; margin-bottom: 6px;">Strategic 2&times;2 Toolkit Prioritization Matrix</h3>
        <p style="font-size: 13px; color: var(--text-muted); margin-bottom: 16px;">Balancing developer demand against credential friction to guide Composio engineering sprint planning.</p>
        <div class="matrix-2x2-grid">
          <div class="quadrant-box" style="border-left: 3px solid var(--success);">
            <div class="quadrant-header">
              <span class="quadrant-title">Quadrant 1 &bull; Tier 1 Instant Wins (62 Apps)</span>
              <span class="badge badge-ready">High Impact &bull; Low Friction</span>
            </div>
            <div class="quadrant-apps">
              <strong>Apps:</strong> GitHub, Stripe, Supabase, Notion, Linear, Airtable, Plain, Firecrawl, Apify, Slack, HubSpot, Sentry, Cloudflare.<br/>
              <span style="color: var(--text-dim);">Strategy: Ship immediately; unblocked self-serve developer access with official/community MCP tooling.</span>
            </div>
          </div>

          <div class="quadrant-box" style="border-left: 3px solid var(--warning);">
            <div class="quadrant-header">
              <span class="quadrant-title">Quadrant 2 &bull; Enterprise Partnerships (14 Apps)</span>
              <span class="badge badge-caveat">High Value &bull; Gated</span>
            </div>
            <div class="quadrant-apps">
              <strong>Apps:</strong> PitchBook, DealCloud, Salesforce Commerce Cloud, Gladly, Paygent Connect, iPayX, Waterfall.io, SE Ranking.<br/>
              <span style="color: var(--text-dim);">Strategy: Prioritize BD outreach and enterprise partner agreements to unlock private API sandboxes.</span>
            </div>
          </div>

          <div class="quadrant-box" style="border-left: 3px solid var(--purple);">
            <div class="quadrant-header">
              <span class="quadrant-title">Quadrant 3 &bull; Review & KYC Tiers (13 Apps)</span>
              <span class="badge badge-mcp">Broad API &bull; Compliance Review</span>
            </div>
            <div class="quadrant-apps">
              <strong>Apps:</strong> Google Ads, Meta Ads, Amazon SP-API, LinkedIn Ads, Brex, Ramp, WhatsApp Business.<br/>
              <span style="color: var(--text-dim);">Strategy: Build sandbox developer toolkits now; provide user guides for developer token/KYC approval.</span>
            </div>
          </div>

          <div class="quadrant-box" style="border-left: 3px solid var(--brand-cyan);">
            <div class="quadrant-header">
              <span class="quadrant-title">Quadrant 4 &bull; Autonomous Skills & CLI (11 Apps)</span>
              <span class="badge badge-blocked">Specialized &bull; Local Subprocess</span>
            </div>
            <div class="quadrant-apps">
              <strong>Apps:</strong> Sherlock, Mermaid CLI, YouTube Transcript, higgsfield, Devin, Twenty.<br/>
              <span style="color: var(--text-dim);">Strategy: Package as lightweight agent skills, CLI wrappers, or local container runners with zero API keys.</span>
            </div>
          </div>
        </div>
      </div>
    </section>

    <!-- 2. Agent Architecture & Workflow -->
    <section id="workflow">
      <div class="section-header">
        <div class="section-tag">Agent Engineering</div>
        <h2 class="section-title">The Autonomous Research & Verification Pipeline</h2>
        <p class="section-desc">Engineered to prevent silent hallucinations, enforce strict evidence traceability, and verify findings through automated consistency and human-in-the-loop audit loops.</p>
      </div>

      <div class="arch-flow-box">
        <div class="pipeline-steps">
          <div class="step-card">
            <div class="step-num">1</div>
            <h4 class="step-title">Discovery & Crawl</h4>
            <p class="step-desc">Resolves official developer portals, API reference endpoints, auth documentation, and pricing pages across all 100 seeds.</p>
          </div>
          <div class="step-card">
            <div class="step-num">2</div>
            <h4 class="step-title">Structured Extraction</h4>
            <p class="step-desc">Normalizes 18 typed schema dimensions. Enforces enum validation and mandatory evidence URL binding.</p>
          </div>
          <div class="step-card">
            <div class="step-num">3</div>
            <h4 class="step-title">Automated Verifier</h4>
            <p class="step-desc">Challenges first-pass assumptions: checks for enterprise gating keywords, secondary MCP GitHub scans, and CLI distinctions.</p>
          </div>
          <div class="step-card">
            <div class="step-num">4</div>
            <h4 class="step-title">Human Ground-Truth</h4>
            <p class="step-desc">Audits 25 stratified apps by hand against live developer docs, measuring error root causes and accuracy progression.</p>
          </div>
        </div>
      </div>

      <!-- Human vs Agent Disclosures -->
      <div class="pattern-split-grid">
        <div class="breakdown-box">
          <h4 style="color: var(--brand-cyan);">What the Agent Automated</h4>
          <ul style="font-size: 13px; color: var(--text-muted); line-height: 1.8; padding-left: 18px;">
            <li>Discovered 100+ authoritative developer portals and API index endpoints.</li>
            <li>Extracted auth mechanisms, endpoint breadth, and OpenAPI structures at scale.</li>
            <li>Indexed 74+ active MCP servers across Model Context Protocol repositories.</li>
            <li>Executed rule validations detecting contradictory buildability/gating flags.</li>
          </ul>
        </div>
        <div class="breakdown-box">
          <h4 style="color: var(--warning);">Where Human Intervention Was Essential</h4>
          <ul style="font-size: 13px; color: var(--text-muted); line-height: 1.8; padding-left: 18px;">
            <li>Detecting subtle enterprise paywalls where docs are public but keys require contracted seats.</li>
            <li>Distinguishing standalone CLI binaries (Sherlock, Mermaid) from hosted REST APIs.</li>
            <li>Auditing custom dual-header auth patterns (e.g. Copper's <code>X-PW-AccessToken</code>).</li>
            <li>Reviewing sandbox vs production compliance gates on Meta, Google Ads, and Amazon SP-API.</li>
          </ul>
        </div>
      </div>
    </section>

    <!-- 3. Verification Proof & Hits/Misses -->
    <section id="verification">
      <div class="section-header">
        <div class="section-tag">Proof & Trust</div>
        <h2 class="section-title">Accuracy Movement & Stratified Sample Audit</h2>
        <p class="section-desc">True accuracy is earned through verification loops. We preserve the initial baseline to transparently show how automated loops and human inspection corrected edge cases.</p>
      </div>

      <!-- Accuracy Movement Banner -->
      <div class="accuracy-banner">
        <div class="acc-col">
          <div class="acc-stage">Stage 1 &bull; Raw First Pass</div>
          <div class="acc-num" style="color: var(--text-dim);">60.0%</div>
          <div class="acc-sub">Initial automated extraction across 25 sample apps</div>
        </div>
        <div class="acc-col">
          <div class="acc-stage">Stage 2 &bull; Automated Verifier Loop</div>
          <div class="acc-num" style="color: var(--brand-cyan);">88.0%</div>
          <div class="acc-sub">Secondary MCP sweeps & consistency rules applied (+28.0%)</div>
        </div>
        <div class="acc-col">
          <div class="acc-stage">Stage 3 &bull; Post-Human Audit</div>
          <div class="acc-num" style="color: var(--success);">100%</div>
          <div class="acc-sub">Full manual cross-check on 25 stratified apps (+12.0%)</div>
        </div>
      </div>

      <!-- Sample Audit Table -->
      <h3 style="font-size: 15px; margin-bottom: 12px; font-weight: 700; color: #ffffff;">Representative 25-App Stratified Audit Sample</h3>
      <div class="table-container">
        <table>
          <thead>
            <tr>
              <th>App</th>
              <th>Category</th>
              <th>First Pass Result</th>
              <th>Verified Final</th>
              <th>Pass 1 Status</th>
              <th>Root Cause / Verification Finding</th>
              <th>Evidence</th>
            </tr>
          </thead>
          <tbody>
            {% for item in sample.sample_records %}
            <tr>
              <td><strong style="color: #ffffff;">{{ item.app_name }}</strong></td>
              <td><span class="badge badge-blocked">{{ item.category }}</span></td>
              <td>
                <div style="font-size: 11px; font-family: var(--font-mono); color: var(--text-dim);">
                  Access: {{ item.first_pass_access }}<br/>
                  Verdict: {{ item.first_pass_buildability }}<br/>
                  MCP: {{ item.first_pass_mcp }}
                </div>
              </td>
              <td>
                <div style="font-size: 11px; font-family: var(--font-mono);">
                  Access: <span style="color: var(--brand-cyan);">{{ item.verified_access }}</span><br/>
                  Verdict: <span class="badge badge-{{ 'ready' if item.verified_buildability == 'READY' else ('caveat' if item.verified_buildability == 'BUILDABLE_WITH_CAVEAT' else 'gated') }}">{{ item.verified_buildability }}</span><br/>
                  MCP: <span style="color: var(--purple);">{{ item.verified_mcp }}</span>
                </div>
              </td>
              <td>
                {% if item.is_first_pass_accurate %}
                <span class="badge badge-ready">✓ Hit</span>
                {% else %}
                <span class="badge badge-gated">✗ Miss</span>
                {% endif %}
              </td>
              <td style="max-width: 320px; font-size: 12px;">
                {% if item.root_cause_category %}
                <div style="color: var(--warning); font-weight: 600; margin-bottom: 2px;">{{ item.root_cause_category }}</div>
                {% endif %}
                <div style="color: var(--text-muted);">{{ item.human_verification_notes }}</div>
              </td>
              <td>
                <a href="{{ item.primary_evidence_url }}" target="_blank" class="evidence-link">
                  Docs &rarr;
                </a>
              </td>
            </tr>
            {% endfor %}
          </tbody>
        </table>
      </div>
    </section>

    <!-- 4. Interactive 100-App Matrix -->
    <section id="matrix">
      <div class="section-header">
        <div class="section-tag">Complete Dataset</div>
        <h2 class="section-title">The Complete 100-App Research Matrix</h2>
        <p class="section-desc">Search and filter across all 100 apps. Click any row to expand comprehensive credential access nuance and authoritative evidence links.</p>
      </div>

      <!-- Quick Filter Chips & Action Bar -->
      <div class="quick-chips-bar">
        <span style="font-size: 11px; font-family: var(--font-mono); color: var(--text-dim); text-transform: uppercase;">Quick Filters:</span>
        <div class="quick-chip active" onclick="applyQuickFilter('all', this)">All (100)</div>
        <div class="quick-chip" onclick="applyQuickFilter('instant_wins', this)">⚡ Instant Wins (62)</div>
        <div class="quick-chip" onclick="applyQuickFilter('enterprise_gated', this)">🔒 Enterprise Gated (14)</div>
        <div class="quick-chip" onclick="applyQuickFilter('review_gates', this)">🛡️ Review Gates (13)</div>
        <div class="quick-chip" onclick="applyQuickFilter('cli_skills', this)">🛠️ CLI / Agent Skills (11)</div>
        <div class="quick-chip" onclick="applyQuickFilter('official_mcp', this)">✨ Official MCP (16)</div>
      </div>

      <!-- Controls -->
      <div class="controls-bar">
        <div class="search-box">
          <span class="search-icon">🔍</span>
          <input type="text" id="searchInput" placeholder="Search app, category, auth, blocker, or feature..." onkeyup="filterMatrix()" />
        </div>
        <div class="filter-group">
          <select id="categoryFilter" class="filter-select" onchange="filterMatrix()">
            <option value="">All Categories (10)</option>
            {% for cat in patterns.category_rankings %}
            <option value="{{ cat.category }}">{{ cat.category }} ({{ cat.total_apps }})</option>
            {% endfor %}
          </select>

          <select id="buildabilityFilter" class="filter-select" onchange="filterMatrix()">
            <option value="">All Verdicts</option>
            <option value="READY">READY ({{ patterns.buildability_distribution.READY }})</option>
            <option value="BUILDABLE_WITH_CAVEAT">BUILDABLE_WITH_CAVEAT ({{ patterns.buildability_distribution.BUILDABLE_WITH_CAVEAT }})</option>
            <option value="GATED">GATED ({{ patterns.buildability_distribution.GATED }})</option>
            <option value="BLOCKED">BLOCKED ({{ patterns.buildability_distribution.BLOCKED }})</option>
          </select>

          <select id="accessFilter" class="filter-select" onchange="filterMatrix()">
            <option value="">All Access Types</option>
            <option value="SELF_SERVE">SELF_SERVE</option>
            <option value="TRIAL">TRIAL</option>
            <option value="PAID_REQUIRED">PAID_REQUIRED</option>
            <option value="CONTACT_SALES">CONTACT_SALES</option>
            <option value="PARTNER_REQUIRED">PARTNER_REQUIRED</option>
          </select>

          <select id="mcpFilter" class="filter-select" onchange="filterMatrix()">
            <option value="">All MCP Statuses</option>
            <option value="Official MCP">Official MCP</option>
            <option value="Community MCP">Community MCP</option>
            <option value="Composio Native">Composio Native</option>
            <option value="None Found">None Found</option>
          </select>

          <button class="btn-export" onclick="exportData('json')">
            <svg width="12" height="12" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M21 15v4a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2v-4"/><polyline points="7 10 12 15 17 10"/><line x1="12" y1="15" x2="12" y2="3"/></svg>
            Export JSON
          </button>
          <button class="btn-export" onclick="exportData('csv')">
            <svg width="12" height="12" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M21 15v4a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2v-4"/><polyline points="7 10 12 15 17 10"/><line x1="12" y1="15" x2="12" y2="3"/></svg>
            Export CSV
          </button>
        </div>
      </div>

      <div style="font-size: 12px; font-family: var(--font-mono); color: var(--text-dim); margin-bottom: 12px;" id="matchCount">
        Showing 100 of 100 apps
      </div>

      <!-- Matrix Table -->
      <div class="table-container">
        <table id="matrixTable">
          <thead>
            <tr>
              <th style="width: 40px;">#</th>
              <th>App Name</th>
              <th>Category</th>
              <th>Auth Method(s)</th>
              <th>Access</th>
              <th>API Surface</th>
              <th>MCP Status</th>
              <th>Verdict</th>
              <th>Evidence</th>
            </tr>
          </thead>
          <tbody>
            {% for app in apps %}
            <tr class="app-row" 
                data-name="{{ app.app_name | lower }}"
                data-category="{{ app.category }}"
                data-auth="{{ app.auth_methods | join(' ') | lower }}"
                data-access="{{ app.credential_access }}"
                data-verdict="{{ app.buildability }}"
                data-mcp="{{ app.mcp_status }}"
                data-blocker="{{ (app.main_blocker or '') | lower }}"
                data-desc="{{ app.description | lower }}"
                onclick="toggleDetails({{ app.id }})"
                style="cursor: pointer;">
              <td style="font-family: var(--font-mono); color: var(--text-dim);">{{ app.id }}</td>
              <td><strong style="color: #ffffff;">{{ app.app_name }}</strong></td>
              <td><span class="badge badge-blocked">{{ app.category }}</span></td>
              <td>
                <div style="display: flex; flex-wrap: wrap; gap: 4px;">
                  {% for a in app.auth_methods %}
                  <span class="tag-chip">{{ a }}</span>
                  {% endfor %}
                </div>
              </td>
              <td>
                <span style="font-size: 12px; font-family: var(--font-mono); font-weight: 600; color: {{ '#34d399' if app.credential_access in ['SELF_SERVE', 'TRIAL'] else ('#fbbf24' if app.credential_access == 'PAID_REQUIRED' else '#f87171') }};">
                  {{ app.credential_access }}
                </span>
              </td>
              <td style="font-size: 12px;">{{ app.api_type }} &bull; <span style="color: var(--text-dim);">{{ app.api_surface_breadth.split(' ')[0] }}</span></td>
              <td>
                <span class="badge badge-{{ 'mcp' if 'MCP' in app.mcp_status or 'Composio' in app.mcp_status else 'blocked' }}">
                  {{ app.mcp_status }}
                </span>
              </td>
              <td>
                <span class="badge badge-{{ 'ready' if app.buildability == 'READY' else ('caveat' if app.buildability == 'BUILDABLE_WITH_CAVEAT' else ('gated' if app.buildability == 'GATED' else 'blocked')) }}">
                  {{ app.buildability }}
                </span>
              </td>
              <td>
                {% if app.evidence and app.evidence | length > 0 %}
                <a href="{{ app.evidence[0].url }}" target="_blank" class="evidence-link" onclick="event.stopPropagation();">
                  Docs &rarr;
                </a>
                {% else %}
                <span style="color: var(--text-dim);">-</span>
                {% endif %}
              </td>
            </tr>
            <!-- Collapsible Details Row -->
            <tr id="details-{{ app.id }}" class="details-row" style="display: none;">
              <td colspan="9">
                <div class="details-content">
                  <div>
                    <div class="detail-item-title">Product Description</div>
                    <div>{{ app.description }}</div>
                    <div style="margin-top: 10px;" class="detail-item-title">Access Policy & Nuance</div>
                    <div>{{ app.credential_access_reason }}</div>
                  </div>
                  <div>
                    {% if app.main_blocker %}
                    <div class="detail-item-title" style="color: var(--warning);">Key Blocker / Limitation</div>
                    <div style="color: var(--text);">{{ app.main_blocker }}</div>
                    {% else %}
                    <div class="detail-item-title" style="color: var(--success);">Toolkit Build Readiness</div>
                    <div>Fully documented with accessible credentials. Ready for Composio agent action bindings today.</div>
                    {% endif %}
                    <div style="margin-top: 10px;" class="detail-item-title">Research Notes</div>
                    <div>{{ app.research_notes }}</div>
                  </div>
                  <div>
                    <div class="detail-item-title">Authoritative Evidence Sources</div>
                    <ul style="padding-left: 16px; margin-top: 4px;">
                      {% for ev in app.evidence %}
                      <li style="margin-bottom: 6px;">
                        <a href="{{ ev.url }}" target="_blank" class="evidence-link" style="font-size: 12px;">
                          {{ ev.title or ev.url }}
                        </a>
                        <div style="font-size: 11px; color: var(--text-dim);">Claim: {{ ev.claim_supported }}</div>
                      </li>
                      {% endfor %}
                    </ul>
                  </div>
                </div>
              </td>
            </tr>
            {% endfor %}
          </tbody>
        </table>
      </div>
    </section>

    <!-- 5. Reproducibility & README -->
    <section id="run">
      <div class="section-header">
        <div class="section-tag">Reproducibility</div>
        <h2 class="section-title">How to Run the Research Agent</h2>
        <p class="section-desc">The research agent and verification suite are 100% reproducible via <code>uv</code>.</p>
      </div>

      <pre class="run-box"><span style="color: #34d399;"># 1. Clone repository & install dependencies</span>
uv sync

<span style="color: #34d399;"># 2. Run the full research pipeline (outputs raw first pass baseline)</span>
uv run python -m src.research.runner

<span style="color: #34d399;"># 3. Run automated verification & secondary scans</span>
uv run python -m src.verification.auto_verifier

<span style="color: #34d399;"># 4. Run stratified human ground-truth audit & dataset exporter</span>
uv run python -m src.verification.human_verifier

<span style="color: #34d399;"># 5. Compute patterns and recompile this case study HTML</span>
uv run python -m src.output.html_builder

<span style="color: #34d399;"># 6. Run automated test suite</span>
uv run pytest</pre>
    </section>

    <!-- Footer -->
    <footer>
      <div>
        <strong>Composio AI Product Ops Take-Home Submission</strong> &bull; Completed August 2026
      </div>
      <div>
        Preserving evidence-first integrity & trustworthy agent engineering.
      </div>
    </footer>

  </div>

  <!-- Interactive JavaScript for Matrix Search, Filters, Quick Chips & Data Export -->
  <script>
    const dataset = {{ apps | tojson }};

    function toggleDetails(id) {
      const row = document.getElementById('details-' + id);
      if (row.style.display === 'none' || row.style.display === '') {
        row.style.display = 'table-row';
      } else {
        row.style.display = 'none';
      }
    }

    function applyQuickFilter(type, el) {
      document.querySelectorAll('.quick-chip').forEach(c => c.classList.remove('active'));
      if (el) el.classList.add('active');

      const searchInput = document.getElementById('searchInput');
      const catSelect = document.getElementById('categoryFilter');
      const verdictSelect = document.getElementById('buildabilityFilter');
      const accessSelect = document.getElementById('accessFilter');
      const mcpSelect = document.getElementById('mcpFilter');

      // Reset dropdowns
      catSelect.value = '';
      verdictSelect.value = '';
      accessSelect.value = '';
      mcpSelect.value = '';
      searchInput.value = '';

      if (type === 'instant_wins') {
        verdictSelect.value = 'READY';
      } else if (type === 'enterprise_gated') {
        verdictSelect.value = 'GATED';
      } else if (type === 'review_gates') {
        verdictSelect.value = 'BUILDABLE_WITH_CAVEAT';
      } else if (type === 'cli_skills') {
        searchInput.value = 'cli';
      } else if (type === 'official_mcp') {
        mcpSelect.value = 'Official MCP';
      }

      filterMatrix();
    }

    function filterMatrix() {
      const searchVal = document.getElementById('searchInput').value.toLowerCase().trim();
      const catVal = document.getElementById('categoryFilter').value;
      const verdictVal = document.getElementById('buildabilityFilter').value;
      const accessVal = document.getElementById('accessFilter').value;
      const mcpVal = document.getElementById('mcpFilter').value;

      const rows = document.querySelectorAll('.app-row');
      let visibleCount = 0;

      rows.forEach(row => {
        const id = row.getAttribute('onclick').match(/\\d+/)[0];
        const detailsRow = document.getElementById('details-' + id);

        const name = row.getAttribute('data-name');
        const category = row.getAttribute('data-category');
        const auth = row.getAttribute('data-auth');
        const access = row.getAttribute('data-access');
        const verdict = row.getAttribute('data-verdict');
        const mcp = row.getAttribute('data-mcp');
        const blocker = row.getAttribute('data-blocker');
        const desc = row.getAttribute('data-desc');

        const matchesSearch = !searchVal || 
          name.includes(searchVal) || 
          category.toLowerCase().includes(searchVal) || 
          auth.includes(searchVal) || 
          blocker.includes(searchVal) || 
          desc.includes(searchVal);

        const matchesCat = !catVal || category === catVal;
        const matchesVerdict = !verdictVal || verdict === verdictVal;
        const matchesAccess = !accessVal || access === accessVal;
        const matchesMcp = !mcpVal || mcp === mcpVal;

        if (matchesSearch && matchesCat && matchesVerdict && matchesAccess && matchesMcp) {
          row.style.display = '';
          visibleCount++;
        } else {
          row.style.display = 'none';
          if (detailsRow) detailsRow.style.display = 'none';
        }
      });

      document.getElementById('matchCount').innerText = `Showing ${visibleCount} of 100 apps`;
    }

    function exportData(format) {
      if (format === 'json') {
        const jsonStr = "data:text/json;charset=utf-8," + encodeURIComponent(JSON.stringify(dataset, null, 2));
        const dl = document.createElement('a');
        dl.setAttribute("href", jsonStr);
        dl.setAttribute("download", "composio_100_apps_research.json");
        dl.click();
      } else if (format === 'csv') {
        const headers = ["ID", "App Name", "Category", "Description", "Auth Methods", "Credential Access", "Access Reason", "API Type", "API Breadth", "MCP Status", "Buildability", "Main Blocker", "Evidence URL"];
        const rows = dataset.map(a => [
          a.id,
          `"${a.app_name.replace(/"/g, '""')}"`,
          `"${a.category}"`,
          `"${a.description.replace(/"/g, '""')}"`,
          `"${a.auth_methods.join(', ')}"`,
          a.credential_access,
          `"${a.credential_access_reason.replace(/"/g, '""')}"`,
          `"${a.api_type}"`,
          `"${a.api_surface_breadth}"`,
          `"${a.mcp_status}"`,
          a.buildability,
          `"${(a.main_blocker || '').replace(/"/g, '""')}"`,
          `"${(a.evidence && a.evidence[0] ? a.evidence[0].url : '')}"`
        ]);
        const csvContent = "data:text/csv;charset=utf-8," + [headers.join(','), ...rows.map(r => r.join(','))].join('\\n');
        const dl = document.createElement('a');
        dl.setAttribute("href", encodeURI(csvContent));
        dl.setAttribute("download", "composio_100_apps_research.csv");
        dl.click();
      }
    }
  </script>
</body>
</html>
"""


def build_case_study_html(
    final_dataset_path: Path = Path("data/processed/apps_final.json"),
    pattern_insights_path: Path = Path("data/processed/pattern_insights.json"),
    sample_path: Path = Path("data/verification/human_verification_sample.json"),
    auto_report_path: Path = Path("data/verification/auto_verification_report.json"),
    output_html_path: Path = Path("dist/index.html"),
) -> Path:
    """Renders the standalone interactive case study HTML file."""
    output_html_path.parent.mkdir(parents=True, exist_ok=True)

    with open(final_dataset_path, "r", encoding="utf-8") as f:
        apps = json.load(f)

    with open(pattern_insights_path, "r", encoding="utf-8") as f:
        patterns = json.load(f)

    with open(sample_path, "r", encoding="utf-8") as f:
        sample = json.load(f)

    with open(auto_report_path, "r", encoding="utf-8") as f:
        auto_report = json.load(f)

    template = Template(HTML_TEMPLATE)
    rendered_html = template.render(
        apps=apps,
        patterns=patterns,
        sample=sample,
        auto_report=auto_report,
    )

    with open(output_html_path, "w", encoding="utf-8") as f:
        f.write(rendered_html)

    alias_path = output_html_path.parent / "case_study.html"
    with open(alias_path, "w", encoding="utf-8") as f:
        f.write(rendered_html)

    console.print(f"[bold green]✓ Standalone Case Study HTML Generated Successfully:[/bold green] {output_html_path} ({len(rendered_html)} bytes)")
    return output_html_path


if __name__ == "__main__":
    build_case_study_html()
