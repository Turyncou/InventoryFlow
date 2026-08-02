import http from 'k6/http';
import { check, sleep } from 'k6';
import { Counter } from 'k6/metrics';

const baseUrl = (__ENV.BASE_URL || 'http://host.docker.internal:8081').replace(/\/$/, '');
const instances = new Counter('healthy_instance_responses');

export const options = {
    scenarios: {
        health: { executor: 'constant-vus', vus: 1, duration: '10s', exec: 'probeHealth' },
    },
    thresholds: {
        checks: ['rate>0.99'],
        http_req_failed: ['rate<0.01'],
    },
};

export function probeHealth() {
    const response = http.get(`${baseUrl}/api/health`);
    const ok = check(response, {
        'health status is 200': (item) => item.status === 200,
        'health includes instance': (item) => Boolean(item.json('instance')),
    });
    if (ok) {
        instances.add(1, { instance: response.json('instance') });
    }
    sleep(0.2);
}
