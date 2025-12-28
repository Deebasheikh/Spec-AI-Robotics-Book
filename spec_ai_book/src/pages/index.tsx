import type {ReactNode} from 'react';
import clsx from 'clsx';
import Link from '@docusaurus/Link';
import useDocusaurusContext from '@docusaurus/useDocusaurusContext';
import Layout from '@theme/Layout';
import Heading from '@theme/Heading';

import styles from './index.module.css';

function HomepageHeader() {
  const {siteConfig} = useDocusaurusContext();
  return (
    <header className={clsx('hero hero--primary', styles.heroBanner)}>
      <div className="container">
        <Heading as="h1" className="hero__title">
          {siteConfig.title}
        </Heading>
        <p className="hero__subtitle">{siteConfig.tagline}</p>
        <div className={styles.buttons}>
          <Link
            className="button button--secondary button--lg"
            to="/docs/intro">
            Start Learning ROS 2
          </Link>
        </div>
      </div>
    </header>
  );
}

function ModuleCard({ title, description, status, link }: { title: string; description: string; status: string; link?: string }) {
  const isComingSoon = status === 'Coming Soon';

  return (
    <div className={clsx('col col--4')}>
      <div className="card-demo padding-horiz--md">
        <div className="card">
          <div className="card__header">
            <h3>{title}</h3>
          </div>
          <div className="card__body">
            <p>{description}</p>
            <span className={clsx('badge', isComingSoon ? 'badge--secondary' : 'badge--success')}>
              {status}
            </span>
          </div>
          {!isComingSoon && link && (
            <div className="card__footer">
              <Link className="button button--primary button--block" to={link}>
                Explore Module
              </Link>
            </div>
          )}
        </div>
      </div>
    </div>
  );
}

function ModulesSection() {
  const modules = [
    {
      title: 'Module 1: ROS 2 Fundamentals',
      description: 'Learn the core concepts of ROS 2 including nodes, topics, services, and messages as they relate to physical AI and robotics applications.',
      status: 'Active',
      link: '/docs/module-1-ros2-fundamentals/chapter-1-ros2-fundamentals'
    },
    {
      title: 'Module 2: Digital Twin Simulation',
      description: 'Learn simulation-first development using Gazebo for physics accuracy and Unity for interaction and visualization.',
      status: 'Active',
      link: '/docs/module-2-digital-twin/chapter-1-gazebo-simulation-basics'
    },
    {
      title: 'Module 3: AI-Robot Brain (NVIDIA Isaac)',
      description: 'Learn AI-driven robot cognition using NVIDIA Isaac Sim and Isaac ROS for perception, localization, and motion planning.',
      status: 'Active',
      link: '/docs/module-3-ai-robot-brain/chapter-1-isaac-sim-foundations'
    },
    {
      title: 'Module 4: AI Integration',
      description: 'Explore how to integrate AI and machine learning models with ROS 2 for intelligent robotic applications.',
      status: 'Coming Soon'
    }
  ];

  return (
    <section className={styles.modulesSection}>
      <div className="container padding-vert--lg">
        <div className="row">
          <div className="col col--12">
            <Heading as="h2" className="text--center margin-bottom--lg">
              Learning Modules
            </Heading>
          </div>
        </div>
        <div className="row">
          {modules.map((module, index) => (
            <ModuleCard
              key={index}
              title={module.title}
              description={module.description}
              status={module.status}
              link={module.link}
            />
          ))}
        </div>
      </div>
    </section>
  );
}

export default function Home(): ReactNode {
  const {siteConfig} = useDocusaurusContext();
  return (
    <Layout
      title={`Welcome to ${siteConfig.title}`}
      description="Learn ROS 2 for humanoid robotics and AI applications">
      <HomepageHeader />
      <main>
        <ModulesSection />
      </main>
    </Layout>
  );
}
