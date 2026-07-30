# Playwright Framework – .NET & React

## Project Summary
The **Playwright Framework – .NET & React** repository provides a full‑stack test automation solution that combines:

* **Playwright** – a modern, cross‑browser automation library.
* **.NET (C#)** – backend test orchestration, test runners, and utilities.
* **React** – a sample client application used as the System Under Test (SUT).

The framework is designed for enterprise‑grade UI testing, CI/CD integration, and extensibility via page‑object patterns.

## Key Features
| Feature | Description |
|---------|-------------|
| Cross‑browser support | Chrome, Edge, Firefox, WebKit |
| Parallel test execution | Scales horizontally via Playwright workers |
| .NET test runner | Uses `Microsoft.Playwright` NuGet package and `xUnit`/`NUnit` |
| React sample app | Demonstrates real‑world UI components |
| CI/CD pipelines | GitHub Actions workflow (`.github/workflows`) |
| Docker support | `Dockerfile` builds a containerized test runner |
| Page‑object library | `page-objects/` contains reusable UI abstractions |
| Test suite | `tests/` holds end‑to‑end (E2E) specifications |
| Configuration | `playwright.config.ts` defines browsers, retries, and reporters |

## Getting Started
1. **Prerequisites**  
   - .NET 7 SDK  
   - Node.js 18+ (for the React client)  
   - Docker (optional, for containerized execution)

2. **Clone the repository**  
   ```bash
   git clone https://github.com/Prats222/playwright-framework-dotnet-react.git
   cd playwright-framework-dotnet-react
   ```

3. **Install dependencies**  
   ```bash
   # Server (C#) dependencies
   dotnet restore Server/PlaywrightReactDotNet.sln

   # Client (React) dependencies
   cd ClientApp
   npm ci
   ```

4. **Run the sample application**  
   ```bash
   # In one terminal
   cd ClientApp
   npm start   # React dev server on http://localhost:3000

   # In another terminal
   cd Server
   dotnet run --project Server/PlaywrightReactDotNet.csproj
   ```

5. **Execute tests**  
   ```bash
   # Run all tests locally
   dotnet test Server/PlaywrightReactDotNet.Tests.csproj

   # Or use the Playwright CLI
   npx playwright test
   ```

6. **CI/CD**  
   The repository includes a GitHub Actions workflow that builds the Docker image, runs tests, and publishes test reports.

## Repository Layout
```
├─ .github/                # CI/CD workflow definitions
├─ ClientApp/              # React front‑end (SUT)
├─ Server/                 # .NET test orchestration & utilities
│   ├─ PlaywrightReactDotNet.sln
│   ├─ PlaywrightReactDotNet.csproj
│   └─ PlaywrightReactDotNet.Tests.csproj
├─ page-objects/           # Reusable page‑object classes (C#)
├─ tests/                  # End‑to‑end test specifications
├─ Dockerfile              # Container image for test runner
├─ playwright.config.ts   # Playwright global configuration
└─ README.md               # This file
```