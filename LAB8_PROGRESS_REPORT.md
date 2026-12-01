# Lab 8: Jenkins CI/CD — Progress Report

## Implementation summary

The Jenkins pipeline for `microblog` automates source checkout, dependency installation, linting and static analysis, unit testing with coverage measurement, SonarQube analysis, quality-gate evaluation, and application packaging. The [Jenkinsfile](./Jenkinsfile) also defines a nightly schedule and a GitHub-push trigger. Slack notifications are configured to avoid failing the pipeline when Slack is unavailable.

The packaging step was revised to create the archive outside the directory being archived and move it into the workspace after creation. This correction was committed and pushed to `main` as `8dbb3e9` (`Fix Jenkins package archive output`).

## Build evidence

| Build | Result | Demonstrates |
|---|---|---|
| #10 | Timed out | The quality-gate wait expired while the SonarQube webhook was not configured. |
| #11 | Passed | SonarQube analysis and quality-gate reporting completed after webhook configuration. |
| #12 | Failed | The strict `Coverage < 80%` condition rejected the project, whose measured coverage was approximately 50.8%. |
| #13 | Failed overall | The quality gate passed with the relaxed threshold, but packaging failed because the archive was created within the directory being archived. |
| #14 | Passed | The complete pipeline passed after the packaging correction, including quality-gate evaluation and artifact archiving. |

## Supporting screenshots

![Quality gate setup](../screenshots/00_quality_gate_setup.png)

**00_quality_gate_setup.png** — Configuration of the `Lab8-strict` quality gate assigned to the `microblog` project.

![Failed quality gate in Jenkins](../screenshots/01_quality_gate_failed_jenkins.png)

**01_quality_gate_failed_jenkins.png** — Jenkins Build #12 displaying the failed quality-gate stage.

![Failed quality gate in SonarQube](../screenshots/01_quality_gate_failed_sonar.png)

**01_quality_gate_failed_sonar.png** — SonarQube project dashboard displaying the failed gate.

![Passing quality gate in Jenkins](../screenshots/02_quality_gate_passed_jenkins.png)

**02_quality_gate_passed_jenkins.png** — Jenkins displaying the passing quality gate after the coverage threshold was reduced.

![Passing quality gate in SonarQube](../screenshots/02_quality_gate_passed_sonar.png)

**02_quality_gate_passed_sonar.png** — SonarQube project dashboard displaying the passing gate.

![SonarQube webhook delivery](../screenshots/04_sonarqube_webhook_delivered.png)

**04_sonarqube_webhook_delivered.png** — Successful delivery of a SonarQube webhook to Jenkins.

![Nightly build configuration](../screenshots/05_nightly_build_config.png)

**05_nightly_build_config.png** — Jenkins job configuration displaying the nightly schedule.

## Incomplete items

- **GitHub webhook:** A successful GitHub webhook delivery and its resulting automatically triggered build have not been verified.
- **Slack:** Slack is not configured; no message delivery or Jenkins Slack configuration has been verified.
- **Jira:** Jira is not configured; no Jira-linked build evidence is available.

## Reflection

This laboratory exercise demonstrated that continuous-integration failures may originate from the build environment and service configuration as well as from application code. Initial setup was delayed by dependency pins that were incompatible with the Python 3.13 environment. SonarQube analysis also initially failed because Jenkins did not provide valid analysis authentication. After correcting the SonarQube configuration and webhook, analysis results could be returned to Jenkins; before the webhook was configured, Build #10 timed out while waiting for the quality-gate response.

The quality-gate exercise provided measurable evidence of threshold enforcement. Build #12 failed when the overall coverage requirement was set to 80%, compared with the project’s measured coverage of approximately 50.8%. Reducing the threshold to 40% allowed the gate to pass. Build #13 exposed an independent packaging defect: `tar` attempted to create its archive inside the directory it was reading. Creating the archive outside that directory addressed the cause, and Build #14 completed successfully.

The resulting pipeline demonstrates source checkout, static analysis, automated testing, coverage reporting, SonarQube quality enforcement, artifact packaging, and scheduled execution. The screenshots document the SonarQube webhook, quality-gate failure and pass, and nightly schedule. GitHub webhook automation, Slack delivery, and Jira integration remain incomplete and are therefore not presented as completed outcomes. Slack notification errors are handled so that missing notification configuration does not prevent otherwise successful pipeline execution.
