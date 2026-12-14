INSERT INTO audit_events (id, actor, tenant_id, action, detail, created_at)
VALUES (
    'id:bigint',
    'actor:text',
    'tenant_id:text',
    'action:text',
    'detail:jsonb',
    'created_at:timestamp with time zone'
  );