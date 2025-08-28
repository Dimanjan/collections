/** @type {import('next').NextConfig} */

const nextConfig = {
  webpack: (config, { isServer }) => {
    // Add a rule to handle JSON files
    config.module.rules.push({
      test: /\.json$/,
      type: 'json',
    });

    return config;
  },
  // Serve static files from the data folder
  async rewrites() {
    return [
      {
        source: '/data/:path*',
        destination: '/data/:path*',
      },
    ];
  },
};

export default nextConfig;
