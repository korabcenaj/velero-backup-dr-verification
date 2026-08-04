# Runbook RB-001: Database Failure & Stateful Recovery

## Symptoms
- Stateful workloads (PostgreSQL, Redis, MinIO) report `CrashLoopBackOff` or connection refusers.
- Application pods report `Connection refused` or `FATAL: database system is shutting down`.

## Initial Diagnostic Commands

```bash
# 1. Check pod status and logs in affected namespace
kubectl get pods -n prod -l app=postgres
kubectl logs -n prod -l app=postgres --tail=100

# 2. Check PVC and Longhorn volume health
kubectl get pvc -n prod
kubectl get volume.longhorn.io -n longhorn-system
```

## Remediation Steps

1. If volume replication is degraded, force Longhorn volume sync via UI or CLI.
2. If database data directory is corrupted, execute Point-in-Time restore from Velero backup:
   ```bash
   velero restore create --from-backup daily-full-20260729000000 --include-namespaces prod
   ```
3. Restart stateful application pods:
   ```bash
   kubectl rollout restart statefulset postgres -n prod
   ```

## Verification

```bash
kubectl exec -it -n prod statefulset/postgres -- pg_isready -U postgres
```
