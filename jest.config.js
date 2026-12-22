// See https://jestjs.io/docs/configuration
module.exports = {
    testEnvironment: 'jsdom',
    roots: ['<rootDir>/wagtailio/static/js'],
    collectCoverageFrom: ['wagtailio/static/js/**/*.{js,ts,tsx}'],
    transform: {
        '^.+\\.(js|ts|tsx)$': 'ts-jest',
    },
};
