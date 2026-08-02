import http from 'k6/http';
import { check, sleep } from 'k6';
import { Counter } from 'k6/metrics';

const baseUrl = (__ENV.BASE_URL || 'http://host.docker.internal:8081').replace(/\/$/, '');
const instances = new Counter('healthy_instance_responses');
const admissionRejections = new Counter('admission_rejections');
const healthFailures = new Counter('health_failures');
const unexpectedOverloadResponses = new Counter('unexpected_overload_responses');

export const options = {
    scenarios: {
        health: { executor: 'constant-vus', vus: 1, duration: '10s', exec: 'probeHealth' },
        overload: {
            executor: 'constant-arrival-rate',
            rate: 60,
            timeUnit: '1s',
            duration: '2s',
            startTime: '12s',
            preAllocatedVUs: 20,
            maxVUs: 50,
            exec: 'probeOverload',
        },
    },
    thresholds: {
        admission_rejections: ['count>0'],
        health_failures: ['count==0'],
        unexpected_overload_responses: ['count==0'],
    },
};

export function probeHealth() {
    const response = http.get(`${baseUrl}/api/health`);
    const ok = check(response, {
        'health status is 200': (item) => item.status === 200,
        'health includes instance': (item) => Boolean(item.json('instance')),
    });
    if (!ok) {
        healthFailures.add(1);
    }
    if (ok) {
        instances.add(1, { instance: response.json('instance') });
    }
    sleep(0.2);
}

export function probeOverload() {
    const response = http.get(`${baseUrl}/api/health`);
    const acceptedOrRejected = check(response, {
        'overload response is bounded': (item) => item.status === 200 || item.status === 503,
    });
    if (!acceptedOrRejected) {
        unexpectedOverloadResponses.add(1);
    }
    if (acceptedOrRejected && response.status === 503) {
        admissionRejections.add(1);
    }
}
