# Quarterly Disaster Recovery Exercise Runbook

## Objective
Validate full platform rebuild, database data integrity, and RTO/RPO compliance under simulated total bare-metal cluster failure.

## Schedule & Cadence
Quarterly (First Saturday of each quarter at 02:00 UTC).

## Step-by-Step Exercise Execution

```bash
# 1. Trigger pre-exercise manual backup snapshot across Velero & Kopia
velero backup create dr-quarterly-pre-test-$(date +%Y%m%d) --wait

# 2. Execute automated restore validation script in sandbox environment
PYTHONPATH=python python3 disaster-recovery/automated-restore-validation.py

# 3. Simulate control plane VIP failover
ssh dev@control1.enterprise.internal "sudo systemctl stop k3s"
# Verify kube-vip migrates Virtual IP 192.168.10.250 to control2 seamlessly

# 4. Verify production workloads (Gitea, PostgreSQL HA, Valkey, Matrix Synapse)
python3 python/enterprise_platform_tools/cli.py audit

# 5. Bring control1 back online
ssh dev@control1.enterprise.internal "sudo systemctl start k3s"
```

## Post-Exercise Deliverable
Update [`disaster-recovery/DR-TEST-REPORT-2026.md`](file:///home/dev/Documents/enterprise-platform-lab/disaster-recovery/DR-TEST-REPORT-2026.md) with measured RTO and RPO metrics.
